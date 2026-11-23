"""Run one OpenHands (Software Agent SDK) agent on the lesson copy, with the local vLLM server as its model.
The agent gets only the user's prompt, unchanged. It works in /workspace/os/job, which holds the copy and nothing else."""
import os, sys, time, json, inspect
from pydantic import SecretStr
from openhands.sdk import LLM, Conversation

PROMPT = ("Its drawings are basic, make it better. Keep the narration, timings and on-screen text exactly the same. return updraged html"
          "\n\nTo see the lesson, run: python3 /workspace/os/tools/shot.py <html file> [scene numbers] - it saves screenshots of the scenes as PNG files; "
          "open them with the file viewer to look at them. Look at every scene before you start and again before you finish.")
JOB = '/workspace/os/job'; OUT = '/workspace/os/out'
MODEL = os.environ['MODEL']; MAXIT = int(os.environ.get('MAXIT', '250'))


def only(cls, **kw):
    """keep the keyword arguments this SDK version accepts"""
    f = getattr(cls, 'model_fields', None)
    names = set(f) if f else set(inspect.signature(cls).parameters)
    return {k: v for k, v in kw.items() if k in names}


llm = LLM(**only(LLM, model='openai/' + MODEL, base_url='http://127.0.0.1:8000/v1', api_key=SecretStr('local'), usage_id='agent', service_id='agent',
                 temperature=0.6, top_p=0.95, top_k=20, max_output_tokens=32768, timeout=1800, num_retries=3, native_tool_calling=True))
if os.environ.get('FORCE_VISION'):
    LLM.vision_is_active = lambda self: True
print('vision active:', llm.vision_is_active(), flush=True)
agent = None
try:
    from openhands.tools.preset.default import get_default_agent
    try: agent = get_default_agent(llm=llm, cli_mode=True)          # no browser tool: the pod has no display
    except TypeError: agent = None
except Exception as e:
    print('preset unavailable', e)
if agent is None:
    from openhands.sdk import Agent, Tool
    try: from openhands.tools.terminal import TerminalTool
    except ImportError: from openhands.tools.execute_bash import TerminalTool
    from openhands.tools.file_editor import FileEditorTool
    from openhands.tools.task_tracker import TaskTrackerTool
    agent = Agent(llm=llm, tools=[Tool(name=TerminalTool.name), Tool(name=FileEditorTool.name), Tool(name=TaskTrackerTool.name)])
print('tools', [getattr(t, 'name', t) for t in getattr(agent, 'tools', [])], flush=True)

events = open(f'{OUT}/events.jsonl', 'a')
def cb(ev):
    try: events.write(json.dumps({'t': round(time.time(), 1), 'type': type(ev).__name__, 'ev': str(ev)[:4000]}) + '\n'); events.flush()
    except Exception: pass

conv = Conversation(**only(Conversation, agent=agent, workspace=JOB, callbacks=[cb], persistence_dir=f'{OUT}/conv',
                           max_iteration_per_run=MAXIT, visualize=False))
t0 = time.time(); print('AGENT START', time.strftime('%H:%M:%S'), flush=True)
conv.send_message(PROMPT)
try:
    conv.run()
finally:
    m = getattr(llm, 'metrics', None)
    print('AGENT END', time.strftime('%H:%M:%S'), round(time.time() - t0), 's', flush=True)
    try: print('METRICS', json.dumps(m.get() if hasattr(m, 'get') else str(m))[:3000], flush=True)
    except Exception as e: print('metrics err', e)
