# Sources

| Source | URL | Version or commit | License | Used for |
|---|---|---|---|---|
| Paper: A First Look into Long-lived BGP Zombies (IMC 2025) | https://doi.org/10.1145/3730567.3764469 ; copy fetched from https://pdf.daknob.net/academic/zombies-imc-2025.pdf | 9-page PDF, sha256 54e4d4b0947713c42facbe4355aed9fbdd884ef9e1fb83004e74b4da39f9a9e0 | CC BY 4.0 (stated in the paper) | Chosen paper; method, Fig. 2 and Fig. 3 numbers |
| Paper: Prefix2Org (IMC 2025) | https://deepakgouda.github.io/assets/pdf/IMC-2025-Prefix2Org.pdf | PDF downloaded 2026-12-01 | not checked | Candidate 2, gate only |
| Prefix2Org dataset README and LICENSE | https://github.com/ISS-GT/Prefix2Org | HEAD on 2026-12-01 (read via raw.githubusercontent.com) | Georgia Tech Acceptable Use Agreement | Candidate 2 data license |
| Prefix2Org code README | https://github.com/ISS-GT/Prefix2Org-Code | HEAD on 2026-12-01 | no LICENSE file (404) | Candidate 2 code license and data needs |
| Georgia Tech College of Computing directory | https://www.cc.gatech.edu/people/alberto-dainotti | read 2026-12-01 | page content | Title, department, email, bio |
| Georgia Tech SCP directory | https://scp.cc.gatech.edu/people/alberto-dainotti | read 2026-12-01 | page content | Title, affiliation, email |
| OpenAlex works API | https://api.openalex.org/works/doi:10.1145/3730567.3764469 and doi:10.1145/3730567.3764485 | queried 2026-12-01 | CC0 metadata | Authorship and affiliation check |
| RIPE RIS raw MRT updates | https://data.ris.ripe.net/rrc25/2024.06/updates.20240605.1200.gz | file of 6,294,901 bytes, cached at cache/ris/ | RIPE NCC RIS terms (not read this session) | Confirmed beacon prefixes 2a0d:3dc1::/32 appear in the archive; parser timing |
| pybgpkit-parser | https://pypi.org/project/pybgpkit-parser/ | 0.25.0, cp39-abi3 macOS arm64 wheel | MIT | MRT parsing with prefix filter (3.7 s per file measured) |
| mrtparse | https://pypi.org/project/mrtparse/ | 2.2.0 wheel | Apache-2.0 | Fallback MRT parser (50.9 s per file measured) |
| BGPzombiesSSL (prior study tool) | https://github.com/romain-fontugne/BGPzombiesSSL | not cloned | GPL-2.0 (GitHub metadata, LICENSE file not read) | Noted only; not used |
