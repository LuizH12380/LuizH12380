<!-- ===================================================================
     README de perfil do GitHub
     1) Troque TODAS as ocorrências de LuizH12380 pelo seu usuário do GitHub
     2) Ajuste links (LinkedIn, e-mail, projetos) e a lista de tecnologias
     =================================================================== -->

<div align="center">

<img src="./assets/banner.svg" width="100%" alt="Luiz Henrique de Jesus — Tech Lead"/>

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&duration=3000&pause=800&color=22D3EE&center=true&vCenter=true&width=640&lines=Gerente+de+Tecnologia+%26+Tech+Lead;Pix%2C+faturamento+e+SaaS+multiempresa;48s+%E2%86%92+150ms+em+37M+registros;Liderando+pessoas+sem+largar+o+c%C3%B3digo" alt="Typing SVG"/>
</a>

<br/>

<a href="https://br.linkedin.com/in/luiz-henrique-de-jesus-3514a7225"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
<a href="https://luizhenriquedejesus.pages.dev"><img src="https://img.shields.io/badge/Portf%C3%B3lio-8FD3FF?style=for-the-badge&logo=cloudflarepages&logoColor=0a2540"/></a>
<img src="https://komarev.com/ghpvc/?username=LuizH12380&style=for-the-badge&color=22d3ee&label=VISITAS" alt="Visitas"/>

</div>

---

## 👨‍💻 Sobre mim

- 🧭 **Gerente de Tecnologia na Dattu** e **Tech Lead na IXC Soft**, com quase 5 anos em ERP e SaaS de produção
- 💳 Pagamentos **Pix Cobrança e Pix Automático** (Banco do Brasil, Santander, Efí), faturamento e conciliação
- ⚡ Performance: busca de CNPJ em 37 milhões de registros de **48 s para 150 ms**
- 👥 Lidero pessoas: one-on-ones, feedback, contratação, mentoria e PDI
- 🤖 Fluxo de engenharia com **agentes de IA** e aprovação humana
- 📍 Chapecó, SC · aberto a oportunidades no Brasil e no exterior

> 🌐 Portfólio completo, projetos e currículos: **[luizhenriquedejesus.pages.dev](https://luizhenriquedejesus.pages.dev)**

## 🛠️ Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=php,ts,js,go,cs,python,nodejs,nestjs,dotnet,react,nextjs&theme=dark&perline=11" /><br/><br/>
<img src="https://skillicons.dev/icons?i=postgres,mysql,redis,prisma,docker,nginx,aws,terraform,githubactions,cloudflare,git,linux&theme=dark&perline=12" />

</div>

## 🚀 Destaques

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🔎 Busca de CNPJ · 48 s → 150 ms</h3>
      <p>Serviço em Go + PostgreSQL sobre ~37 milhões de registros, com atualização semanal automática e reversível.</p>
      <img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white"/> <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white"/>
    </td>
    <td width="50%" valign="top">
      <h3>🚢 Deploy blue-green · −87% na imagem</h3>
      <p>Docker + Nginx: build do backend de 8,2 min para 111 s, imagem de 3,45 GB para 452 MB e zero erros 5xx nos ensaios.</p>
      <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"/> <img src="https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=white"/>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>💳 Pix Cobrança & Pix Automático</h3>
      <p>Integrações com Banco do Brasil, Santander e Efí: webhooks, consultas, conciliação, testes e documentação.</p>
      <img src="https://img.shields.io/badge/PHP-777BB4?style=flat-square&logo=php&logoColor=white"/> <img src="https://img.shields.io/badge/REST-0A2540?style=flat-square"/>
    </td>
    <td width="50%" valign="top">
      <h3>📨 Pipeline unificado de WhatsApp</h3>
      <p>Três provedores num pipeline assíncrono com BullMQ e Redis, webhooks com HMAC e eventos idempotentes.</p>
      <img src="https://img.shields.io/badge/BullMQ-FF5C8A?style=flat-square"/> <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white"/>
    </td>
  </tr>
</table>

## 🧪 Projetos open source

Projetos pessoais para praticar engenharia de ponta a ponta: specs com **OpenSpec**, decisões em **ADRs**, **TDD/BDD** e CI verde em todos. Os de AWS são descritos em **Terraform** e testados na **LocalStack**, sem custo de nuvem.

### ☁️ AWS

| Projeto | O que é | Stack |
|---|---|---|
| [aws-serverless-tickets](https://github.com/LuizH12380/aws-serverless-tickets) | API serverless de chamados com SLA por prioridade | Lambda · API Gateway · DynamoDB |
| [aws-event-pipeline](https://github.com/LuizH12380/aws-event-pipeline) | Pipeline orientado a eventos com fila de erros (DLQ) e idempotência | S3 · SQS · Lambda |
| [aws-netdiag-monitor](https://github.com/LuizH12380/aws-netdiag-monitor) | Monitor de rede com métricas, alarmes, dashboard e SLO | EventBridge · CloudWatch · SNS |
| [aws-static-site-terraform](https://github.com/LuizH12380/aws-static-site-terraform) | Site estático com deploy por OIDC, sem chave fixa | S3 · CloudFront · GitHub Actions |

### 🛰️ Rede, observabilidade e IA

| Projeto | O que é | Stack |
|---|---|---|
| [status-monitor](https://github.com/LuizH12380/status-monitor) | Página de status sem servidor · [ver ao vivo](https://luizh12380.github.io/status-monitor/) | TypeScript · Actions · Pages |
| [netdiag-mcp-server](https://github.com/LuizH12380/netdiag-mcp-server) | Servidor MCP com ferramentas de diagnóstico seguras para agentes de IA | Python · MCP |
| [netdiag-cli](https://github.com/LuizH12380/netdiag-cli) | CLI de diagnóstico de rede: DNS, latência, perda e rota | Python · uv |
| [agents-md-generator](https://github.com/LuizH12380/agents-md-generator) | Gera um AGENTS.md enxuto a partir do repositório (context engineering) | TypeScript · Node |

### 📐 Engenharia de software

| Projeto | O que é | Stack |
|---|---|---|
| [support-tickets-api](https://github.com/LuizH12380/support-tickets-api) | API de chamados com DDD estratégico e cenários BDD em português | TypeScript · Fastify |
| [sdd-starter-kit](https://github.com/LuizH12380/sdd-starter-kit) | Template de repositório com OpenSpec, ADRs e CI prontos | Template · Vitest |
| [pensar-antes-de-codar](https://github.com/LuizH12380/pensar-antes-de-codar) | Trilha de estudos: SDD, BDD, TDD, ADR, DDD e programação com IA | Docs as Code |

## 📊 Estatísticas

<div align="center">

<img height="170" src="https://raw.githubusercontent.com/LuizH12380/LuizH12380/stats/stats.svg" alt="Estatísticas no GitHub"/>
<img height="170" src="https://raw.githubusercontent.com/LuizH12380/LuizH12380/stats/langs.svg" alt="Linguagens mais usadas"/>

<img src="https://raw.githubusercontent.com/LuizH12380/LuizH12380/stats/streak.svg" width="70%" alt="Sequência de contribuições em dias úteis"/>

<img src="https://raw.githubusercontent.com/LuizH12380/LuizH12380/stats/activity.svg" width="100%" alt="Contribuições nos últimos 31 dias"/>

</div>

## 🐍 A cobrinha comendo minhas contribuições

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/LuizH12380/LuizH12380/output/github-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/LuizH12380/LuizH12380/output/github-snake.svg"/>
  <img alt="Cobrinha das contribuições" src="https://raw.githubusercontent.com/LuizH12380/LuizH12380/output/github-snake-dark.svg"/>
</picture>
</div>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:22d3ee,100:a78bfa&height=120&section=footer&text=Valeu%20pela%20visita!&fontSize=28&fontColor=ffffff&animation=twinkling&fontAlignY=70" width="100%"/>

</div>
