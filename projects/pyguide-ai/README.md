<p align="center"><a href="./pyguide-ai.zip"><img src="https://img.shields.io/badge/%F0%9F%93%A6-Download%20ZIP-2563EB?style=for-the-badge" alt="Download PyGuide AI project ZIP"></a> <a href="../README.md"><img src="https://img.shields.io/badge/←-All%20Projects-334155?style=for-the-badge" alt="All projects"></a></p>

# PyGuide AI — Smart Python Learning Engine

<p align="center"><a href="https://github.com/Farhanillahiclass/farhan-ai-engineering-lab/stargazers"><img src="https://img.shields.io/github/stars/Farhanillahiclass/farhan-ai-engineering-lab?style=for-the-badge&logo=github&label=%E2%AD%90%20Star&color=E3B341" alt="Star AI Engineering Lab"></a> <a href="https://github.com/Farhanillahiclass"><img src="https://img.shields.io/github/followers/Farhanillahiclass?style=for-the-badge&logo=github&label=Follow&color=2563EB" alt="Follow Muhammad Farhan"></a></p>

<p align="center"><img src="./portfolio-visuals/hero.svg" alt="PyGuide AI isometric project banner" width="100%"></p>

<p align="center"><img src="https://img.shields.io/badge/Python-0D9488?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Streamlit-0D9488?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"> <img src="https://img.shields.io/badge/JSON-0D9488?style=for-the-badge&logo=json&logoColor=white" alt="JSON"></p>

> An interactive learning assistant that helps beginners explore Python concepts through explanations, real-life examples and code snippets.

## Visual overview

<p align="center"><img src="./portfolio-visuals/architecture.svg" alt="PyGuide AI architecture" width="100%"></p>
<p align="center"><img src="./portfolio-visuals/project-cards.svg" alt="PyGuide AI modules" width="100%"></p>

## Features

- Streamlit web interface and command-line interface.
- Topic matching using direct, substring and keyword matching.
- JSON-based knowledge base with definitions, examples, syntax and keywords.
- Beginner-focused Python topics including variables, collections, control flow, functions, OOP, exceptions, file I/O and JSON.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

CLI mode:

```bash
python main.py
```

## Repository structure (verified)

```text
simple_ai_chatbot/
├── app.py          # Streamlit web interface
├── main.py         # Command-line interface
├── intents.json    # Python learning topics and examples
├── requirements.txt
├── LICENSE
└── README.md
```

## 🎬 Demo

[Watch the PyGuide AI demonstration](https://youtu.be/j7-jUHT5Yzw)


## Technical scope and behaviour

PyGuide AI is a small knowledge-base-driven Python learning assistant. Its documented content is stored in intents.json, and topic matching uses direct, substring and keyword matching. The project provides two interfaces: a Streamlit web app (app.py) and a command-line app (main.py).

| Area | Detail |
|---|---|
| Input | A learner's Python topic or question text |
| Knowledge source | Local JSON entries with definitions, syntax, examples and keywords |
| Matching | Rule/keyword-based matching |
| Output | A matching explanation or example from the knowledge base |
| Interfaces | Streamlit and CLI |

### Capability boundary

Despite the AI name, the documented implementation is a local knowledge-base matcher; the README does not establish a generative LLM, semantic embedding search or model-training pipeline. It is therefore best understood as a beginner educational chatbot prototype. Its answer quality is limited by the coverage and wording of intents.json. Add topics and tests to improve coverage, and handle unmatched questions clearly rather than implying that every Python question can be answered.

## Support and contact


- [GitHub](https://github.com/Farhanillahiclass) · [LinkedIn](https://www.linkedin.com/in/muhammadfarhanmrs/) · [YouTube](https://www.youtube.com/@FarhanMRSDeveloper)
- [MRS Researcher Profile](https://mrsplatform.tech/team/muhammad-farhan/)