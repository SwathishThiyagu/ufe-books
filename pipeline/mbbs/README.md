# MBBS Phase 1 syllabus

`pack/universal_mbbs.json` has the same shape as `pack/universal.json`, so `make_packet.py` works on it:

    python3 pack/make_packet.py pack/universal_mbbs.json mb-phys 1 packets/mb-phys-u1.json
    python3 pack/make_packet.py pack/universal_mbbs.json --list mbbs

MBBS has one national curriculum, so there is no college comparison: the only source is the National Medical Commission's
Competency Based Undergraduate Curriculum for the Indian Medical Graduate, Volume I-2024 (issued with the CBME Curriculum
2024 guidelines, 12 Sep 2024). The universities list holds one entry, `nmc`.

| Subject | id | NMC code | NMC topics | Competencies | Units | Chapters |
|---|---|---|---|---|---|---|
| Human Anatomy | mb-anat | AN | 82 | 413 | 12 | 82 |
| Physiology | mb-phys | PY | 12 | 136 | 14 | 104 |
| Biochemistry | mb-bioch | BC | 14 | 84 | 10 | 66 |

Every NMC competency sits in exactly one chapter (`codes` on each subtopic); `build_mbbs.py` checks that against the NMC totals.
The competency lines in `comp_*.txt` are short paraphrases of the NMC wording, read from a college's printed copy of Volume I;
re-check against the NMC PDF before quoting them.

Medical books need a stricter fact review than engineering ones: no drug doses, every number and every clinical statement
checked against a standard textbook, and a reviewer thread that is not the writer.
