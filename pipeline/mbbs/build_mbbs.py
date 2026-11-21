"""Build universal_mbbs.json: the MBBS Phase 1 syllabus (Anatomy, Physiology, Biochemistry) in the same shape as
universal.json, from the NMC Competency Based Undergraduate Curriculum for the Indian Medical Graduate, Volume I-2024
(issued with the CBME Curriculum 2024 guidelines of 12 Sep 2024). Every NMC competency lands in exactly one subtopic;
the script checks that against the NMC totals (AN 82/413, PY 12/136, BC 14/84)."""
import json, re, sys

def load(f, p):
    tops, comps = {}, {}
    for l in open(f, encoding='utf-8'):
        l = l.strip()
        if not l: continue
        m = re.match(rf'({p}\d+)\.(\d+) (.+)', l)
        if m: comps[f'{m.group(1)}.{m.group(2)}'] = m.group(3); continue
        m = re.match(rf'({p}\d+) (.+)', l)
        tops[m.group(1)] = m.group(2)
    return tops, comps

AN_T, AN_C = load('comp_an.txt', 'AN')
PY_T, PY_C = load('comp_py.txt', 'PY')
BC_T, BC_C = load('comp_bc.txt', 'BC')

slug = lambda s: re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s.lower())).strip('-')

def kw(t):
    words = [w for w in re.split(r'[,;:&()/]| and ', t.lower()) if w.strip()]
    return [w.strip() for w in words][:4]

# ---------------- Anatomy: units of NMC topics (a subtopic = one NMC topic)
AN_UNITS = [
    ('General Anatomy: Terms, Bones, Muscles, Skin and Systems', range(1, 8)),
    ('Upper Limb', range(8, 14)),
    ('Lower Limb', range(14, 21)),
    ('Thorax', range(21, 26)),
    ('Head and Neck I: Skull, Face and Neck', [26, 27, 28, 29, 30, 32, 34, 35]),
    ('Head and Neck II: Orbit, Mouth, Nose, Larynx, Ear and Eye', [31, 33, 36, 37, 38, 39, 40, 41, 43]),
    ('Abdomen', [44, 45, 46, 47, 54, 55]),
    ('Pelvis, Perineum, Back and Sectional Anatomy', [48, 49, 42, 50, 51, 52, 53]),
    ('Neuroanatomy', range(56, 65)),
    ('General Histology', range(65, 73)),
    ('Human Genetics and Ethics in Anatomy', [73, 74, 75, 82]),
    ('General Embryology', range(76, 82)),
]
def an_units():
    out = []
    for n, (name, tops) in enumerate(AN_UNITS, 1):
        subs, where = [], []
        for t in tops:
            code = f'AN{t}'
            codes = sorted([c for c in AN_C if c.split('.')[0] == code], key=lambda c: int(c.split('.')[1]))
            title = AN_T[code][0].upper() + AN_T[code][1:]
            subs.append(dict(t=title, id=slug(title), codes=codes, unis=['nmc'], match=kw(title), tags=[]))
            where += [f'{c} {AN_C[c]}' for c in codes]
        out.append(dict(n=n, name=name, subtopics=subs, where=[dict(uni='nmc', course='Anatomy (AN), NMC CBME 2024', unit=n, title=name, topics=where)]))
    return out

# ---------------- Physiology and Biochemistry: units of NMC topics, subtopics = groups of competencies
PY_UNITS = [
    ('General Physiology', [('Cell structure, functions and intercellular communication', ['PY1.1']), ('Homeostasis and feedback control', ['PY1.2']),
        ('Apoptosis', ['PY1.3']), ('Transport across cell membranes', ['PY1.4']), ('Body fluid compartments and their measurement', ['PY1.5']),
        ('pH and buffer systems of the body', ['PY1.6']), ('Resting membrane potential and action potential', ['PY1.7'])]),
    ('Haematology', [('Blood composition and plasma proteins', ['PY2.1', 'PY2.2']), ('Haemoglobin', ['PY2.3']),
        ('Erythropoiesis, anaemias, polycythaemia and jaundice', ['PY2.4', 'PY2.5']), ('White blood cells and immunity', ['PY2.6', 'PY2.7']),
        ('Platelets and haemostasis', ['PY2.8', 'PY2.9']), ('Blood groups, blood banking and transfusion', ['PY2.10']),
        ('Haematology practicals: counts, indices, ESR and other tests', ['PY2.11', 'PY2.12', 'PY2.13'])]),
    ('Nerve and Muscle Physiology', [('Neuron and neuroglia', ['PY3.1']), ('Nerve fibres and their properties', ['PY3.2']),
        ('Nerve injury, degeneration and regeneration', ['PY3.3']), ('Neuromuscular junction and its disorders', ['PY3.4', 'PY3.5']),
        ('Skeletal muscle: fibre types and contraction', ['PY3.6', 'PY3.7']), ('Smooth muscle', ['PY3.8']),
        ('Types of contraction, muscle energy and myopathies', ['PY3.9', 'PY3.10']), ('Ergography and nerve-muscle experiments', ['PY3.11', 'PY3.12'])]),
    ('Gastro-intestinal Physiology', [('Functional anatomy of the gut and GI hormones', ['PY4.1', 'PY4.2']), ('Saliva', ['PY4.3']),
        ('Gastric secretion and gastric function tests', ['PY4.4']), ('Pancreatic secretion and exocrine function tests', ['PY4.5']),
        ('Intestinal secretion, digestion and absorption', ['PY4.6', 'PY4.7']), ('GI motility and defecation', ['PY4.8']),
        ('Liver and gallbladder', ['PY4.9']), ('Gut-brain axis, applied GI physiology and abdominal examination', ['PY4.10', 'PY4.11', 'PY4.12'])]),
    ('Cardiovascular Physiology I: The Heart', [('Functional anatomy of the heart and coronary circulation', ['PY5.1']), ('Properties of cardiac muscle', ['PY5.2']),
        ('Origin and conduction of the cardiac impulse', ['PY5.3']), ('Cardiac cycle and heart sounds', ['PY5.4']),
        ('Electrocardiogram', ['PY5.5']), ('ECG changes, arrhythmias and heart block', ['PY5.6'])]),
    ('Cardiovascular Physiology II: Circulation and Blood Pressure', [('Haemodynamics', ['PY5.7']), ('Regulation of the circulation', ['PY5.8']),
        ('Heart rate and cardiac output', ['PY5.9', 'PY5.10']), ('Blood pressure', ['PY5.11']), ('Regional circulations and microcirculation', ['PY5.12']),
        ('Shock, syncope and heart failure', ['PY5.13']), ('Clinical skills: BP, pulse, ECG and CVS examination', ['PY5.14', 'PY5.15', 'PY5.16'])]),
    ('Respiratory Physiology', [('Functional anatomy and non-respiratory functions of the lungs', ['PY6.1']), ('Mechanics of breathing, lung volumes and capacities', ['PY6.2']),
        ('Compliance, surfactant, airway resistance, V/Q ratio and diffusion', ['PY6.3']), ('Transport of oxygen and carbon dioxide', ['PY6.4']),
        ('Regulation of respiration', ['PY6.5']), ('Hypoxia, cyanosis, dyspnoea, oxygen therapy and artificial respiration', ['PY6.6', 'PY6.11']),
        ('Lung function tests, spirometry and respiratory examination', ['PY6.7', 'PY6.10', 'PY6.12', 'PY6.13']), ('High altitude and deep-sea diving', ['PY6.8', 'PY6.9'])]),
    ('Renal Physiology', [('Functional anatomy of the kidney', ['PY7.1']), ('Juxtaglomerular apparatus and renin-angiotensin system', ['PY7.2']),
        ('Formation of urine', ['PY7.3']), ('Concentration and dilution of urine', ['PY7.4']), ('Renal regulation of fluid, electrolytes and acid-base', ['PY7.5']),
        ('Micturition and cystometry', ['PY7.6', 'PY7.7']), ('Renal function tests and clearance', ['PY7.8']), ('Dialysis and renal transplant', ['PY7.9'])]),
    ('Endocrine Physiology', [('Hormone action and the hypothalamic-pituitary axis', ['PY8.1']), ('Pituitary hormones', ['PY8.2']), ('Thyroid', ['PY8.3']),
        ('Adrenal gland', ['PY8.4']), ('Parathyroid, bone and calcium', ['PY8.5']), ('Endocrine pancreas', ['PY8.6']), ('Thymus and pineal gland', ['PY8.7'])]),
    ('Reproductive Physiology', [('Sex determination and differentiation', ['PY9.1']), ('Puberty', ['PY9.2']), ('Male reproductive physiology', ['PY9.3']),
        ('Female reproductive physiology and the menstrual cycle', ['PY9.4', 'PY9.5']), ('Contraception', ['PY9.6']),
        ('Pregnancy, parturition, lactation and pregnancy tests', ['PY9.7', 'PY9.8']), ('Menopause, infertility and IVF', ['PY9.9', 'PY9.10'])]),
    ('Central Nervous System I: Signals, Sensation and Spinal Cord', [('Organisation of the nervous system and the autonomic nervous system', ['PY10.1', 'PY10.2']),
        ('Neurotransmitters and synapses', ['PY10.3', 'PY10.4']), ('Reflexes', ['PY10.5']), ('Sensory receptors', ['PY10.6']),
        ('Somatic sensation and ascending tracts', ['PY10.7']), ('Pain', ['PY10.8']), ('Descending tracts: UMN and LMN lesions', ['PY10.9']),
        ('Spinal cord lesions', ['PY10.10'])]),
    ('Central Nervous System II: The Brain', [('Cerebellum', ['PY10.11']), ('Basal ganglia', ['PY10.12']), ('Tone, posture and control of movement', ['PY10.13']),
        ('Thalamus', ['PY10.14']), ('Hypothalamus and limbic system', ['PY10.15']), ('Cerebral cortex', ['PY10.16']),
        ('Reticular activating system, sleep and EEG', ['PY10.17']), ('Memory, learning and speech', ['PY10.18']),
        ('Clinical examination of the nervous system', ['PY10.19', 'PY10.20'])]),
    ('Special Senses', [('Smell and taste', ['PY11.1', 'PY11.2']), ('The ear and equilibrium', ['PY11.3']), ('Hearing and hearing tests', ['PY11.4']),
        ('The eye and the visual pathway', ['PY11.5']), ('Optics of the eye and refractive errors', ['PY11.6']), ('Vision and colour vision', ['PY11.7'])]),
    ('Integrated Physiology', [('Temperature regulation', ['PY12.1', 'PY12.2']), ('Physiology of exercise', ['PY12.3']),
        ('Sedentary life, obesity and metabolic syndrome', ['PY12.4']), ('Infant physiology and growth', ['PY12.5']), ('Physiology of ageing', ['PY12.6']),
        ('Brain death', ['PY12.7']), ('Physiology of yoga and meditation', ['PY12.8']), ('General examination and basic life support', ['PY12.9', 'PY12.10'])]),
]
BC_UNITS = [
    ('The Cell and Enzymes', [('Cell organisation and membranes', ['BC1.1']), ('Enzymes, isoenzymes, coenzymes and classification', ['BC2.1']),
        ('Enzyme activity and kinetics', ['BC2.2']), ('Enzyme inhibition and enzymes as drugs', ['BC2.3']), ('Clinical enzymology', ['BC2.4', 'BC2.5'])]),
    ('Carbohydrates', [('Chemistry of carbohydrates', ['BC3.1']), ('Digestion and absorption of carbohydrates', ['BC3.2']),
        ('Major pathways: glycolysis, TCA cycle, gluconeogenesis and glycogen', ['BC3.3']), ('Minor pathways and their disorders', ['BC3.4']),
        ('Blood glucose regulation and diabetes mellitus', ['BC3.5']), ('Interpreting carbohydrate lab results', ['BC3.6'])]),
    ('Lipids', [('Chemistry of lipids', ['BC4.1']), ('Digestion and absorption of lipids', ['BC4.2']), ('Fatty acid oxidation and ketone bodies', ['BC4.3']),
        ('Triglyceride and cholesterol metabolism', ['BC4.4']), ('Lipoproteins and atherosclerosis', ['BC4.5']), ('Eicosanoids', ['BC4.6']),
        ('Fatty liver, gallstones and obesity', ['BC4.7']), ('Interpreting lipid lab results', ['BC4.8'])]),
    ('Proteins and Immunology', [('Amino acids', ['BC5.1']), ('Protein structure and function', ['BC5.2']), ('Digestion and absorption of proteins', ['BC5.3']),
        ('Plasma proteins and electrophoresis', ['BC5.4']), ('Immunoglobulins and immunity', ['BC5.5']), ('Ammonia metabolism and the urea cycle', ['BC5.6']),
        ('Special products of amino acids and inborn errors', ['BC5.7']), ('Haem, haemoglobin, porphyrins and jaundice', ['BC5.8', 'BC5.9'])]),
    ('Extracellular Matrix, Integration of Metabolism and Oxidative Stress', [('Extracellular matrix', ['BC6.1', 'BC6.2']), ('Protein targeting and sorting', ['BC6.3']),
        ('Integration of metabolism', ['BC7.1']), ('Biological oxidation', ['BC7.2']), ('Xenobiotics', ['BC12.1']),
        ('Free radicals, antioxidants and oxidative stress', ['BC12.2', 'BC12.3'])]),
    ('Vitamins and Nutrition', [('Fat-soluble and water-soluble vitamins', ['BC8.1']), ('Dietary components and dietary fibre', ['BC8.2']),
        ('Protein energy malnutrition', ['BC8.3']), ('Diet in childhood, pregnancy and disease', ['BC8.4']), ('Obesity and metabolic syndrome', ['BC8.5']),
        ('Nutritive value of foods, energy content and glycaemic index', ['BC8.6', 'BC14.23'])]),
    ('Minerals, Water and Acid-Base Balance', [('Iron, calcium and copper', ['BC9.1']), ('Magnesium, zinc, phosphorus and trace elements', ['BC9.2']),
        ('Water, electrolytes and acid-base balance', ['BC9.3']), ('Measuring pH and blood gases', ['BC14.2'])]),
    ('Molecular Biology', [('Nucleotides and nucleic acids', ['BC10.1']), ('Purine synthesis and salvage', ['BC10.2']), ('Purine breakdown and gout', ['BC10.3']),
        ('Replication, transcription and translation', ['BC10.4']), ('DNA repair and mutations', ['BC10.5']), ('Regulation of gene expression', ['BC10.6']),
        ('Molecular techniques in diagnosis and treatment', ['BC10.7'])]),
    ('Organ Function Tests, Hormones and Cancer', [('Kidney, liver, thyroid and adrenal function tests', ['BC11.1']), ('Reproductive hormones and prenatal screening', ['BC11.2']),
        ('Oncogenes, p53 and apoptosis', ['BC13.1']), ('Tumour markers and cancer therapy', ['BC13.2']), ('HIV and AIDS', ['BC13.3']),
        ('Alcohol metabolism', ['BC13.4']), ('Artificial intelligence in the clinical lab', ['BC13.5'])]),
    ('Clinical Biochemistry Laboratory', [('Lab safety and biomedical waste', ['BC14.1']), ('Urine analysis', ['BC14.3', 'BC14.4', 'BC14.5']),
        ('Colorimetry and spectrophotometry', ['BC14.6']), ('Blood glucose, OGTT and HbA1c', ['BC14.7', 'BC14.22']),
        ('Urea, creatinine, uric acid and clearance', ['BC14.8', 'BC14.9', 'BC14.10']), ('Proteins, bilirubin and liver enzymes', ['BC14.11', 'BC14.13', 'BC14.16']),
        ('Lipid profile and LDL calculation', ['BC14.12', 'BC14.15']), ('Calcium, phosphorus, body fluids and CSF', ['BC14.14', 'BC14.17']),
        ('Instruments, errors, quality control and interpreting tests', ['BC14.18', 'BC14.19', 'BC14.20', 'BC14.21', 'BC14.24'])]),
]
def grouped_units(spec, comps, course):
    out = []
    for n, (name, groups) in enumerate(spec, 1):
        subs, where = [], []
        for title, codes in groups:
            subs.append(dict(t=title, id=slug(title), codes=codes, unis=['nmc'], match=kw(title), tags=[]))
            where += [f'{c} {comps[c]}' for c in codes]
        out.append(dict(n=n, name=name, subtopics=subs, where=[dict(uni='nmc', course=course, unit=n, title=name, topics=where)]))
    return out

def check(units, comps, label):
    seen = [c for u in units for s in u['subtopics'] for c in s['codes']]
    dup = {c for c in seen if seen.count(c) > 1}
    miss = set(comps) - set(seen)
    assert not dup and not miss, (label, dup, miss)
    return len(seen)

subj = lambda sid, name, aka, code, units, n_t, n_c: dict(
    id=sid, name=name, aka=aka, group='MBBS Phase 1', departments=['mbbs'], dept='mbbs', scope='mbbs', usual_sem=1,
    taught_at=['nmc'], main_course_at=['nmc'], syllabi_compared=['nmc'], course_names={'nmc': [f'{name} ({code})']},
    course_used={'nmc': f'{name} ({code}), NMC Competency Based Undergraduate Curriculum 2024, Volume I: {n_t} topics, {n_c} competencies'}, units=units)

an, py, bc = an_units(), grouped_units(PY_UNITS, PY_C, 'Physiology (PY), NMC CBME 2024'), grouped_units(BC_UNITS, BC_C, 'Biochemistry (BC), NMC CBME 2024')
counts = {k: check(u, c, k) for k, u, c in (('AN', an, AN_C), ('PY', py, PY_C), ('BC', bc, BC_C))}
assert counts == {'AN': 413, 'PY': 136, 'BC': 84}, counts
U = dict(generated='22 Nov 2026', scope_note='MBBS follows one national curriculum, so the only syllabus is the NMC list; no college syllabi are compared.',
         source=dict(name='National Medical Commission: Competency Based Undergraduate Curriculum for the Indian Medical Graduate, Volume I-2024',
                     issued_with='Guidelines for Competency Based Medical Education (CBME) Curriculum 2024, NMC letter of 12 Sep 2024',
                     copy_read='KUHS-affiliated college copy (Amala Institute of Medical Sciences, Syllabus for UG programme MBBS 2024, Volume 01); Anatomy totals cross-checked with the MGM Institute of Health Sciences adoption (AN: 82 topics, 413 competencies)',
                     note='Competency lines are short paraphrases of the NMC wording, for planning; the books follow the competencies, not these exact words.'),
         universities=['National Medical Commission (CBME Curriculum 2024)'], order=['nmc'], departments={'mbbs': 'MBBS'},
         subjects=[subj('mb-anat', 'Human Anatomy', ['Anatomy', 'Gross Anatomy'], 'AN', an, 82, 413),
                   subj('mb-phys', 'Physiology', ['Human Physiology'], 'PY', py, 12, 136),
                   subj('mb-bioch', 'Biochemistry', ['Medical Biochemistry'], 'BC', bc, 14, 84)])
json.dump(U, open(sys.argv[1] if len(sys.argv) > 1 else 'universal_mbbs.json', 'w'), ensure_ascii=False, indent=1)
for s in U['subjects']:
    print(s['id'], s['name'], len(s['units']), 'units,', sum(len(u['subtopics']) for u in s['units']), 'subtopics')
    for u in s['units']: print('   ', u['n'], u['name'], len(u['subtopics']))
