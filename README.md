<p align="center">
  <img width="100%" src="./assets/hero.svg" alt="Matheus Pereira Bernardes — AI Engineering Senior II — Obsidian Telemetry Hero" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Google%20AI-Professional%20Certificate-0d121c?style=flat-square&logo=google&logoColor=f8fafc&labelColor=06080d" alt="Google AI Professional Certificate" />
  <img src="https://img.shields.io/badge/Meta-Tech%20Provider-0d121c?style=flat-square&logo=meta&logoColor=38bdf8&labelColor=06080d" alt="Meta Tech Provider" />
  <img src="https://img.shields.io/badge/WhatsApp%20Cloud%20API-Official-0d121c?style=flat-square&logo=whatsapp&logoColor=38bdf8&labelColor=06080d" alt="WhatsApp Cloud API" />
  <a href="mailto:matheusbernardes.ai@gmail.com">
    <img src="https://img.shields.io/badge/Email-matheusbernardes.ai%40gmail.com-0d121c?style=flat-square&logo=gmail&logoColor=f8fafc&labelColor=06080d" alt="Email" />
  </a>
</p>

<p align="center">
  <img width="100%" src="./assets/credentials.svg" alt="Google AI Professional Certificate and Meta Tech Provider machined plaques" />
</p>

<p align="center">
  <img width="100%" src="./assets/telemetry.svg" alt="Live GitHub activity heatmap, 41 repositories, and language spectrum telemetry" />
</p>

<details open>
<summary id="english"><strong>English</strong> · default</summary>

<br />

I am **Matheus Pereira Bernardes**, an AI Engineer focused on production agents, applied automation, and reliable software systems. Most recently **AI Engineering Senior II at MAVI.AI** and previously **Founder/CTO & Head of Automation and AI at Grupo KAMI**, with a background in Information Systems (UEG), Industrial Automation (IF Goiano), and Electrotechnics (CQT).

I build systems engineered for real operations: hybrid retrieval, shadow-agent validation before regressions reach customers, official Meta integrations, and observable services where latency, failure modes, and unit cost are measured from day one.

## Production architecture

<p align="center">
  <img width="100%" src="./assets/architecture-flow.svg" alt="Multi-agent production pipeline from channels through hybrid RAG and agents to shadow validation and observability" />
</p>

## Selected work

| Area | What I built |
| --- | --- |
| **Shadow Agent & SDR validation** | Simulated diverse customer profiles against production SDR workflows to score satisfaction, measure revenue leakage, and catch hallucinations continuously (`MAVI.AI`). |
| **Automated client onboarding** | Event-driven pipeline triggered by contract signature and payment confirmation: provisioned Google Drive folders, created/added clients to WhatsApp team groups, and granted Kanban project access (`MAVI.AI`). |
| **Hybrid RAG & lead enrichment** | Retrieval layer combining BM25 lexical search, vector embeddings (`pgvector`/`Qdrant`), Agent Query decomposition, and reranking, paired with controlled scraping (retries, rotating proxies, cost caps) and LLM scoring (`Grupo KAMI`). |
| **Production agents & evals** | Agents for support, qualification, scheduling, and billing with `LangGraph`, `LangChain`, `CrewAI`, and `Agno`, backed by test datasets, groundedness checks, structured output validation, fallback rules, and human handoff. |
| **Observability & tracing** | End-to-end telemetry with `LangSmith`, `Grafana`, `Prometheus`, and structured logs covering latency, execution cost, tool failure rates, and handoff ratios. |
| **Business automation & OCR** | Official `WhatsApp Cloud API` workflows, automated collections, contract renewal alerts, simultaneous supplier quotation (`procurement`), and a `React`/`Node.js` + `Tesseract OCR` homologation platform. |

## Technical stack

| Domain | Technologies |
| --- | --- |
| **AI, Agents & NLP** | LLMs, Hybrid RAG (`BM25`, embeddings, reranking, Agent Query), Shadow Agents, `LangGraph`, `LangChain`, `LangSmith`, `CrewAI`, `Agno`, Tool Calling, Evals, Guardrails, `Tesseract OCR`, Google AI (`Gemini`, `AI Studio`) |
| **Languages** | `TypeScript`, `JavaScript`, `Python`, `C`, `Bash` |
| **Backend & Meta** | `Node.js`, `Express`, `Fastify`, REST APIs, Webhooks, `JWT`, `WhatsApp Cloud API`, `Facebook Graph API` |
| **Frontend** | `React`, operational dashboards, internal tools |
| **Data & Search** | `PostgreSQL`, `pgvector`, `Qdrant`, `MongoDB`, `Supabase`, `Redis` |
| **Observability** | `LangSmith`, `Grafana`, `Prometheus`, structured logs, cost/latency/quality telemetry |
| **Infra & Security** | `Docker`, `Linux`, `NGINX`, `Cloud Run`, `Git`/`GitHub` (worktrees, PRs, Actions CI/CD), `DevSecOps`, hardening |

## Working principles

Inspired by Isaac Asimov's laws of robotics, production automation should respect a strict hierarchy: **do no harm, obey explicit human intent, and preserve uptime only without violating the first two**.

- **Safety before autonomy:** no agent executes critical actions without boundaries, payload validation, and audit trails.
- **Explicit human control:** least privilege, clear escalation paths, and straightforward human handoff.
- **Observability as a requirement:** if a decision cannot be traced, evaluated, and cost-accounted, it is not ready for production.

Outside software: volunteer judge at national and international **FIRST / SESI Robotics** tournaments (`2022 – 2026`), former robotics team lead (`Strategy & Innovation Award`, PID line-following autonomous robot), and English **B2** (Australia exchange).

</details>

<br />

<details>
<summary id="pt-br"><strong>Português (PT-BR)</strong> · clique para expandir</summary>

<br />

Sou **Matheus Pereira Bernardes**, Engenheiro de IA focado em agentes em produção, automação aplicada e sistemas confiáveis. Atuação mais recente como **AI Engineering Senior II na MAVI.AI** e anteriormente **Founder/CTO e Head de Automação e IA no Grupo KAMI**, com formação em Sistemas de Informação (UEG), Automação Industrial (IF Goiano) e Eletrotécnica (CQT).

Construo sistemas pensados para operar em ambiente real: busca híbrida, validação contínua com shadow agents antes que regressões cheguem ao usuário, integrações oficiais no ecossistema Meta e serviços observáveis com latência, erro e custo acompanhados desde o início.

## Projetos e entregas em destaque

| Frente | O que foi construído |
| --- | --- |
| **Shadow Agent e validação de SDRs** | Simulação de perfis de clientes no fluxo de atendimento para gerar relatórios de satisfação, medir evasão de receita (*revenue leakage*) e prevenir alucinações continuamente (`MAVI.AI`). |
| **Onboarding automatizado** | Fluxo acionado por assinatura de contrato e confirmação de pagamento: criação e compartilhamento de pasta no Google Drive, inclusão em grupo de WhatsApp com a equipe e acesso ao painel Kanban (`MAVI.AI`). |
| **RAG híbrido e qualificação de leads** | Recuperação combinando busca lexical (`BM25`), embeddings vetoriais (`pgvector`/`Qdrant`), *Agent Query* e *reranking*, integrada a pipeline de scraping controlado (retries, proxies rotativos, controle de custo) e scoring por LLM (`Grupo KAMI`). |
| **Agentes em produção e evals** | Agentes para atendimento, qualificação, agendamento e cobrança com `LangGraph`, `LangChain`, `CrewAI` e `Agno`, apoiados por datasets de teste, verificação de *groundedness*, saídas estruturadas, fallback e escalonamento humano. |
| **Observabilidade** | Monitoramento ponta a ponta com `LangSmith`, `Grafana`, `Prometheus` e logs estruturados para latência, custo por execução, taxa de erro e taxa de *handoff* humano. |
| **Automações operacionais e OCR** | Integrações oficiais via `WhatsApp Cloud API`, régua de cobrança, alertas contratuais, *procurement* com cotações simultâneas e plataforma web (`React`/`Node.js` + `Tesseract OCR`) para preenchimento automático de formulários. |

## Princípios de engenharia

Inspirado nas leis da robótica de Isaac Asimov, sistemas autônomos em produção precisam respeitar uma hierarquia clara: **não causar dano, obedecer à intenção humana legítima e manter a operação apenas sem violar os dois primeiros pontos**.

- **Segurança antes de autonomia:** nenhum agente executa ações críticas sem limites, validação de payloads e trilha de auditoria.
- **Controle humano explícito:** permissões mínimas, escopo claro e escalonamento previsível para atendimento humano.
- **Observabilidade como requisito:** se uma decisão não pode ser rastreada, avaliada e precificada, ainda não está pronta para produção.

Fora das telas: juiz em torneios nacionais e internacionais de robótica **FIRST / SESI** (`2022 – 2026`), ex-líder de equipe de robótica (prêmio de Estratégia e Inovação, robô autônomo com controle PID) e inglês **B2** (intercâmbio na Austrália).

</details>
