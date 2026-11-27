# ElevenVoice — Contexto Completo e Guia de Setup para IA

Leia este arquivo antes de qualquer tarefa. Ele contém tudo que uma nova sessão de IA precisa saber.

---

## 1. O Que É o ElevenVoice

App desktop gratuito e open-source (AGPL-3.0) para clonagem de voz, TTS, dublagem, transcrição e narração em 646 idiomas. Roda offline com motores locais.

- **Marca:** Sempre **ElevenVoice** (não "OmniVoice", não "ElevenLabs")
- **Stack:** Electron + React (frontend) | Python FastAPI + PyTorch (backend)
- **Modelos:** OmniVoice (k2-fsa), PocketTTS, CosyVoice, IndexTTS, VoxCPM2
- **Site:** https://elevenvoice.sbs (Vercel, anime.js, Lenis)
- **Licença:** AGPL-3.0 — manter créditos ao VoiceStudio em `LICENSE-NOTICE.md`

---

## 2. Regras Absolutas (NÃO FAZER)

| ❌ NÃO FAÇA | ✅ FAÇA EM VEZ DISSO |
|---|---|
| Adicionar `Co-Authored-By: AI` em commits | Autor: `Hylander <143346477+Hylanderry@users.noreply.github.com>` |
| Responder em inglês | Responder sempre em **português do Brasil** |
| Rodar testes paralelos / jobs pesados simultâneos | Um job por vez. Testes em série. PC tem GTX 1650 4GB + 16GB RAM |
| Apagar arquivos permanentemente sem confirmar | Preferir Lixeira; confirmar antes de deletar |
| Renomear `omnivoice*`, `bin/omnivoice-tts-*` ou IDs de engine | São nomes reais do modelo k2-fsa |
| Expor `.env`, chaves API ou credenciais em commits | Usar `.gitignore` e variáveis de ambiente |
| Fazer push direto na `main` sem commit limpo | Commits atômicos, mensagem descritiva |
| Instalar pacotes globais sem avisar | Instalar no `.venv` ou via `bun`/`uv` |
| Modificar `AGENTS.md` ou `CLAUDE.md` sem pedir | Confirmar mudanças em arquivos de configuração de IA |
| Ignorar falhas de typecheck ou testes | Corrigir antes de declarar conclusão |

---

## 3. Estrutura do Projeto

```
D:/Projetos - GITHUB/ElevenVoice/
├── backend/                    # Motor Python (FastAPI)
│   ├── api/routers/            # Endpoints REST (/tts, /clone, /transcribe, etc.)
│   ├── services/               # Lógica: chunked_tts, audio_dsp, speaker_clone, ssml_lite
│   ├── engines/                # Adapters: pockettts/, omnivoice_subprocess/, cosyvoice_gguf/
│   ├── core/                   # Config, version, agent_access
│   └── tests/                  # Testes unitários (pytest)
├── electron/                   # App desktop (Electron + React)
│   ├── src/main/               # Processo principal: index.ts, ipc.ts, site-browser.ts
│   ├── src/renderer/src/       # UI React: features/, components/, hooks/, i18n/
│   └── electron.vite.config.ts # Build config com code splitting
├── omnivoice/                  # Biblioteca OmniVoice (k2-fsa, terceiros)
├── website/                    # Site estático (Vercel)
├── deploy/                     # Dockerfile e configs de deploy
├── mobile/                     # Apps iOS/Android herdados (não publicados)
├── scripts/                    # Scripts utilitários
├── .venv/                      # Virtual environment Python
├── SETUP-IA.md                 # ← ESTE ARQUIVO
└── AGENTS.md                   # Regras resumidas para agentes (local, fora do git)
```

---

## 4. Dependências do Sistema

### Obrigatórias (Windows)
```powershell
# Python 3.12+
winget install Python.Python.3.12

# Node.js 20+ ou Bun 1.1+
winget install OpenJS.NodeJS.LTS
# OU
winget install Oven-sh.Bun

# Git
winget install Git.Git

# FFmpeg (crítico para áudio)
winget install Gyan.FFmpeg
```

### Opcionais
- **CUDA Toolkit 12.x** — aceleração GPU (NVIDIA GTX 1650+)
- **Docker Desktop** — build da imagem `ghcr.io/hylanderry/elevenvoice`
- **Vercel CLI** — deploy do site (`npm i -g vercel`)

---

## 5. Dependências Python (Backend)

Instalar: `bun run setup:api` ou manualmente:
```bash
cd D:/Projetos - GITHUB/ElevenVoice
uv venv .venv --python 3.12
uv pip install -e ".[dev]"
```

### Pacotes Críticos Instalados
| Pacote | Versão | Uso |
|--------|--------|-----|
| fastapi | ≥0.136 | API server |
| uvicorn | ≥0.30 | ASGI server |
| torch | ≥2.8 | Inferência TTS |
| torchaudio | ≥2.8 | Processamento de áudio |
| transformers | ≥5.15 | Modelos HuggingFace |
| accelerate | latest | Otimização de inferência |
| pydub | latest | Manipulação de áudio |
| soundfile | 0.14 | Leitura/escrita WAV/FLAC |
| numpy | 2.2.6 | Arrays numéricos |
| scipy | 1.17.1 | Processamento de sinal |
| pedalboard | 0.9.20 | Efeitos DSP (compressor, reverb) |
| librosa | 0.11.0 | Análise de áudio e features |
| unidecode | latest | Normalização texto (acentos → ASCII) |
| num2words | latest | Número → texto por extenso |
| whisperx | latest | Transcrição + alinhamento forçado |
| bandit | 1.9.4 | Security linting |
| semgrep | latest | Static analysis |
| ruff | latest | Linter Python rápido |
| mypy | latest | Type checking |
| black | 26.10.1 | Formatter |
| pytest | 9.1.1 | Test runner |

---

## 6. Dependências Frontend (Electron)

Instalar: `bun install`

### Pacotes Críticos
| Pacote | Uso |
|--------|-----|
| electron ≥33 | Runtime desktop |
| electron-vite | Build tooling |
| react ≥18 | UI framework |
| @tanstack/react-store | State management |
| @radix-ui/* | Componentes acessíveis (dialog, dropdown, tabs, tooltip) |
| @tanstack/react-virtual | Listas virtualizadas |
| i18next + react-i18next | Internacionalização (22 idiomas) |
| lucide-react | Ícones |
| animejs + lenis | Animações e smooth scroll (site) |

---

## 7. Variáveis de Ambiente

Criar `.env` na raiz (NÃO commitar):
```env
ELEVENVOICE_BIND_HOST=127.0.0.1
ELEVENVOICE_PORT=3900
ELEVENVOICE_MODEL=auto          # auto | pockettts | omnivoice | cosyvoice | indextts
ELEVENVOICE_LICENCES_ACCEPTED_BY_DEFAULT=1
# ELEVENVOICE_API_KEY=sua-chave  # Opcional: acesso remoto
# HF_HOME=D:/.../.cache/hf      # Opcional: cache de modelos
```

---

## 8. Comandos Rápidos

```bash
# Setup completo
bun install && bun run setup:api

# Dev
bun run desktop              # App Electron completo
bun run dev:api              # Só motor (porta 3900)

# Qualidade
cd electron && bun run typecheck                          # TypeScript check
PYTHONUTF8=1 .venv/Scripts/python.exe -m pytest -q -p no:cacheprovider backend/tests/  # Backend tests
cd electron && bun run test -- --maxWorkers=2             # Frontend tests
ruff check backend/                                       # Lint
black --check backend/                                    # Format check
mypy backend/                                             # Type check Python

# Deploy site
cd website && vercel deploy --prod --yes

# Release
gh release create vX.Y.Z --target main --latest
```

---

## 9. Skills e Ferramentas de IA

### Skills Disponíveis (Claude Code)
| Skill | Uso |
|-------|-----|
| `/workflow-authoring` | Orquestrar multi-agentes para tarefas complexas |
| `/design-sync` | Sincronizar design system local com claude.ai/design |
| `/permissions` | Gerenciar permissões de ferramentas |
| `/config` | Configurar preferências da sessão |

### MCP Servers Configurados
| Server | Endpoint | Uso |
|--------|----------|-----|
| ElevenVoice MCP | `http://127.0.0.1:3900/mcp/` | API do motor TTS |
| craft-anything | Local | Análise de binários e investigação forense |
| plugin:hostinger | Hostinger API | Deploy e gerenciamento de hosting |

### Ferramentas de Desenvolvimento
| Ferramenta | Comando | Uso |
|------------|---------|-----|
| bandit | `bandit -r backend/` | Security scanning Python |
| semgrep | `semgrep scan --config auto backend/` | Static analysis |
| ruff | `ruff check backend/` | Linter rápido |
| mypy | `mypy backend/` | Type checking Python |
| black | `black backend/` | Auto-formatter |
| pytest | `pytest backend/tests/` | Test runner |
| vitest | `bun run test` (electron/) | Test runner frontend |

---

## 10. Modificações Recentes (Novembro 2026)

### Áudio — Correção de "Pincado" e Qualidade
| Arquivo | Mudança | Impacto |
|---------|---------|---------|
| `backend/services/chunked_tts.py` | Crossfade equal-power (seno/cosseno) 80ms | Elimina cliques nas junções de chunks |
| `backend/services/chunked_tts.py` | Trim threshold -50 dBFS, keep margin 60ms | Preserva consoantes suaves e transientes |
| `backend/services/chunked_tts.py` | Silêncio automático: vírgulas 120ms, pontos 250ms | Narrações respeitam pontuação |
| `backend/services/ssml_lite.py` | Tag `[pause Nms]` adicionado | Pausas explícitas no markup |
| `backend/services/speaker_clone.py` | Crossfade equal-power entre slices de referência | Clonagem sem artefatos de clique |
| `backend/services/audio_dsp.py` | Compressor mastering attack 2ms → 8ms | Preserva plosivas naturais ('p', 'b', 't') |
| `backend/services/audio_dsp.py` | Floor normalização -50 → -40 dBFS | Evita amplificação de renders degradados |

### Segurança
| Arquivo | Mudança |
|---------|---------|
| `electron/src/main/index.ts` | CSP header via `onHeadersReceived` |
| `website/vercel.json` | CSP + HSTS + Permissions-Policy headers |
| `deploy/Dockerfile` | Non-root user (UID 1000), removido build-essential |
| `electron/src/main/ipc.ts` | Trust guards em `filesRevealPath` e `filesExtractScript` |
| `backend/services/tts_backend.py` | Bounded HTTP read 200 MB |
| `backend/services/dub_pipeline.py` | VTT file size guard 10 MB |
| `backend/api/routers/exports.py` | Zombie subprocess reaping |
| `.dockerignore` | Expandido: secrets, dev dirs, website, mobile |

### Performance
| Arquivo | Mudança |
|---------|---------|
| `electron/src/renderer/.../translation-agent-dock.tsx` | React.memo + useMemo |
| `electron/electron.vite.config.ts` | Code splitting: vendor-react, vendor-ui, vendor-virtual |
| `backend/services/engine_disk_usage.py` | LRU cache bounded a 32 entradas |
| `electron/src/renderer/src/hooks/use-realtime-events.tsx` | WebSocket stale closure fix via useRef |

### Backend — PocketTTS
| Arquivo | Mudança |
|---------|---------|
| `backend/engines/pockettts/main.py` | `guess_language()` auto-detect pt/en/es/fr/de/it |
| `backend/tests/test_pockettts_language.py` | 8 testes cobrindo detecção de idioma |

---

## 11. Dados e Caminhos

| Item | Caminho |
|------|---------|
| Banco de dados | `%APPDATA%\ElevenVoice\data\elevenvoice.db` |
| Logs | `%APPDATA%\ElevenVoice\data\elevenvoice.log` |
| Cache de modelos | `%LOCALAPPDATA%\ElevenVoice\hf_cache` |
| Config background | `%APPDATA%\ElevenVoice\background.json` |
| Preferências | `%APPDATA%\ElevenVoice\preferences.json` |

---

## 12. Pendências Conhecidas

- [ ] Instalador v2.0.0 não testado em PC limpo
- [ ] Imagem Docker `ghcr.io/hylanderry/elevenvoice` não publicada
- [ ] Links de ajuda apontam para `docs/` inexistente (404)
- [ ] Galeria pública de vozes vem de repo terceiro (`debpalash/omnivoice-gallery`)
- [ ] Correções de UI (textos/caixas vazando) pendentes de varredura
- [ ] Emoções avançadas ([whisper], [angry], [excited]) dependem de suporte dos modelos
- [ ] Re-enable `sandbox: true` no Electron quando electron-vite suportar ESM preload

---

## 13. Notas para IA

1. **PC frágil**: GTX 1650 4 GB, 16 GB RAM. Já reiniciou por excesso de carga. UM JOB PESADO POR VEZ.
2. **Testes em série**: `pytest` sem `-n`, `vitest --maxWorkers=2`.
3. **Idioma**: Responder SEMPRE em português do Brasil.
4. **Commits**: Autor `Hylander <143346477+Hylanderry@users.noreply.github.com>`. NUNCA adicionar `Co-Authored-By`.
5. **Exclusão**: Preferir Lixeira. Confirmar antes de apagar permanentemente.
6. **Falhas aceitas**: Testes de mobile (sherpa-onnx, mp3), `test_native_notice_checkout`, gguf build, ffmpeg_utils, gitleaks pinned commit — falhas conhecidas por CRLF/Windows.
7. **Contexto**: Este arquivo (`SETUP-IA.md`) é a fonte primária de contexto. Leia-o no início de cada sessão.
8. **MCP**: Endpoint em `http://127.0.0.1:3900/mcp/`. API OpenAI-compatível em `/v1` (modelos `tts-1`, `whisper-1`).

---

*Última atualização: 2026-11-27 | Commit: Otimizações de áudio, segurança e performance (Nov 2026)*