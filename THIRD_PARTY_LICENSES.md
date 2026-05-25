# Third-Party Licenses

This document lists the third-party software included in or used by MAGIC Data Agent Skills.

---

## Python Dependencies

| Package | License | URL |
|---------|---------|-----|
| pandas | BSD-3-Clause | https://pandas.pydata.org |
| numpy | BSD-3-Clause | https://numpy.org |
| scipy | BSD-3-Clause | https://scipy.org |
| matplotlib | matplotlib License (BSD-compatible) | https://matplotlib.org |
| seaborn | BSD-3-Clause | https://seaborn.pydata.org |
| plotly | MIT | https://plotly.com/python/ |
| pandera | MIT | https://pandera.readthedocs.io |
| chardet | LGPL-2.1 | https://github.com/chardet/chardet |
| tabulate | MIT | https://github.com/astanin/python-tabulate |
| pyarrow | Apache-2.0 | https://arrow.apache.org/docs/python/ |
| openpyxl | MIT | https://openpyxl.readthedocs.io |
| rapidfuzz | MIT | https://github.com/rapidfuzz/RapidFuzz |
| jinja2 | BSD-3-Clause | https://palletsprojects.com/p/jinja/ |
| pyyaml | MIT | https://pyyaml.org |
| data-designer | Apache-2.0 | https://github.com/gretelai/gretel-trainer |
| tiktoken | MIT | https://github.com/openai/tiktoken |
| sqlalchemy | MIT | https://www.sqlalchemy.org |
| huggingface_hub | Apache-2.0 | https://github.com/huggingface/huggingface_hub |
| httpx | BSD-3-Clause | https://www.python-httpx.org |
| psutil | BSD-3-Clause | https://github.com/giampaolo/psutil |

> **Note:** `chardet` is licensed under LGPL-2.1 (weak copyleft). It is used as an unmodified library dependency for character encoding detection.

---

## Node.js Dependencies (CLI installer)

Direct dependencies only. Transitive dependencies are MIT, ISC, BSD, or Apache licensed.

| Package | License |
|---------|---------|
| chalk | MIT |
| commander | MIT |
| @inquirer/prompts | MIT |
| ora | MIT |
| fast-glob | MIT |

---

## Adapted Code

### OpenSpec

Portions of the CLI installer were adapted from **OpenSpec** by Fission AI.

- Repository: https://github.com/Fission-AI/OpenSpec
- Copyright: Copyright (c) Fission AI
- License: MIT
- Adapted components: tool registry pattern, CLI command structure, command format adapter architecture

Full license text: see [`cli/LICENSE-THIRD-PARTY`](cli/LICENSE-THIRD-PARTY)

---

## Data Licenses

This repository contains **no bundled third-party data**. Skill scripts may access user-provided data or external APIs at runtime under licenses the user controls.
