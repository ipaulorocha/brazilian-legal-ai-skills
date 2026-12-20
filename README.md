# Brazilian Legal AI Skills

Reusable, Portuguese-first agent skills and a small offline privacy-check utility for drafting assistance, procedural checklists, and safe preparation of legal text. This is an independent, early-stage open-source project. It is not affiliated with any court or government institution.

## Why it exists

Many general-purpose AI tools are optimized for English-language and commercial development workflows. This project gives Portuguese-speaking developers and legal professionals a starting point for structured, reviewable legal assistance. It prioritizes human verification, traceability, and privacy.

## Quick start

1. Browse the reusable instructions under `skills/`. Load the relevant SKILL.md in an agent that supports file-based skills, or use the instructions as a starting point in your own tool.
2. Use only public or synthetic examples when experimenting. Do not upload court records or restricted workplace information.
3. Run the offline privacy scanner on text files before sharing them:

```sh
python3 privacy_check.py examples/synthetic_draft.txt
python3 -m unittest discover -s tests -v
```

The scanner reports categories and line numbers, without revealing the matched values. An exit status of 1 means potential identifiers were found; 2 means an input error occurred. It is a basic pattern check, not anonymization, legal compliance certification, or a guarantee that a file contains no confidential material.

## Skills

| Skill | Purpose |
| --- | --- |
| Legal drafting | Structure a concise draft with clear sources, uncertainty and actionable commands. |
| Procedural review | Identify the next procedural step and distinguish essential from unnecessary actions. |
| Privacy review | Detect sensitive information before sharing and require human review. |

## Development and contribution

The project has no third-party runtime dependencies. Python 3.10 or newer is recommended. Open an issue with a reproducible synthetic example, propose improvements via a pull request, and run the tests before contributing. See CONTRIBUTING.md and SECURITY.md.

## Roadmap

- Expand synthetic examples across civil and criminal procedure.
- Improve identifier detection and documentation; add support for more text formats.
- Add a reproducible evaluation suite for agent instructions.

This project provides drafting assistance only; users must verify all facts, current legal sources, jurisdiction-specific requirements, and the resulting text. It does not provide legal advice or automate judicial decisions.

## License

MIT. See LICENSE.

---

## Português (Brasil)

Coleção independente de instruções reutilizáveis para agentes de IA, com foco em redação jurídica, revisão de providências processuais e privacidade. Não representa órgão público. A ferramenta local de verificação sinaliza possíveis identificadores sem imprimir os seus valores; ela não substitui anonimização nem revisão humana.

Use somente dados fictícios ou públicos cuja divulgação seja autorizada. Revise a legislação vigente, a competência, o procedimento e os fatos antes de utilizar qualquer minuta. Contribuições são bem-vindas mediante exemplos sintéticos e testes reproduzíveis.
