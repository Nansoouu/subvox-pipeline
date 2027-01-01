<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Subvox-00A86B?style=for-the-badge&logo=github&logoColor=white">
    <img alt="Subvox" src="https://img.shields.io/badge/Subvox-00A86B?style=for-the-badge&logo=github&logoColor=white" width="200">
  </picture>
</p>

<h1 align="center">Subvox Pipeline</h1>

<p align="center">
  <strong>Le moteur open-source de traduction vidéo.</strong><br/>
  Télécharger. Transcrire. Traduire. Incruster. Une pipeline, toutes les langues.
</p>

<p align="center">
  <a href="#features">Features</a> •
  <a href="#quick-start">Quick Start</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#api">API</a> •
  <a href="#contributing">Contributing</a>
</p>

<p align="center">
  <a href="../../README.md"><img src="https://img.shields.io/badge/🇬🇧-English-blue" alt="English"></a>
  <a href="README.fr.md"><img src="https://img.shields.io/badge/🇫🇷-Français-blue" alt="Français"></a>
  <a href="README.es.md"><img src="https://img.shields.io/badge/🇪🇸-Español-green" alt="Español"></a>
  <a href="README.pt.md"><img src="https://img.shields.io/badge/🇵🇹-Português-brightgreen" alt="Português"></a>
  <a href="README.de.md"><img src="https://img.shields.io/badge/🇩🇪-Deutsch-orange" alt="Deutsch"></a>
  <a href="README.it.md"><img src="https://img.shields.io/badge/🇮🇹-Italiano-red" alt="Italiano"></a>
  <a href="README.nl.md"><img src="https://img.shields.io/badge/🇳🇱-Nederlands-brightblue" alt="Nederlands"></a>
  <a href="README.pl.md"><img src="https://img.shields.io/badge/🇵🇱-Polski-purple" alt="Polski"></a>
  <a href="README.ru.md"><img src="https://img.shields.io/badge/🇷🇺-Русский-purple" alt="Русский"></a>
  <a href="README.uk.md"><img src="https://img.shields.io/badge/🇺🇦-Українська-yellow" alt="Українська"></a>
  <a href="README.ar.md"><img src="https://img.shields.io/badge/🇸🇦-العربية-lightgrey" alt="العربية"></a>
  <a href="README.hi.md"><img src="https://img.shields.io/badge/🇮🇳-हिन्दी-orange" alt="हिन्दी"></a>
  <a href="README.fa.md"><img src="https://img.shields.io/badge/🇮🇷-فارسی-green" alt="فارسی"></a>
  <a href="README.he.md"><img src="https://img.shields.io/badge/🇮🇱-עברית-blue" alt="עברית"></a>
  <a href="README.zh.md"><img src="https://img.shields.io/badge/🇨🇳-中文-critical" alt="中文"></a>
  <a href="README.ja.md"><img src="https://img.shields.io/badge/🇯🇵-日本語-blueviolet" alt="日本語"></a>
  <a href="README.ko.md"><img src="https://img.shields.io/badge/🇰🇷-한국어-brightblue" alt="한국어"></a>
  <a href="README.tr.md"><img src="https://img.shields.io/badge/🇹🇷-Türkçe-red" alt="Türkçe"></a>
  <a href="README.vi.md"><img src="https://img.shields.io/badge/🇻🇳-Tiếng Việt-brightgreen" alt="Tiếng Việt"></a>
  <a href="README.id.md"><img src="https://img.shields.io/badge/🇮🇩-Bahasa Indonesia-red" alt="Bahasa Indonesia"></a>
</p>

<p align="center">  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/python-3.14-blue" alt="Python">
  <img src="https://img.shields.io/badge/FFmpeg-required-orange" alt="FFmpeg">
  <img src="https://img.shields.io/github/stars/Nansouoouu/subvox-pipeline?style=flat&color=yellow" alt="Stars">
  <img src="https://img.shields.io/github/issues/Nansouoouu/subvox-pipeline?style=flat&color=red" alt="Issues">
  <img src="https://img.shields.io/github/actions/workflow/status/Nansouoouu/subvox-pipeline/ci.yml?branch=main&label=CI" alt="CI">
  <img src="https://img.shields.io/badge/Docker-ready-2496ED?logo=docker" alt="Docker">
</p>

---

## ✨ Story

> J'ai 35 ans. Pendant 10 ans, j'ai dirigé une entreprise. Puis j'ai découvert la tech.
>
> Ce n'était pas un pivot de carrière. C'était une révélation. La possibilité de construire, depuis mon terminal, des outils qui traversent les frontières.
>
> Subvox est né de cette obsession : et si on pouvait prendre n'importe quelle vidéo, un discours politique coréen, un tutoriel en allemand, une conférence en arabe, et la rendre accessible dans ta langue maternelle, en quelques minutes, sans perdre la voix, le ton, l'intention ?
>
> Subvox, c'est aussi l'idée de contribuer communautairement pour rendre accessible à tous la traduction de contenu vidéo. Contrairement à **Veed.io**, **Kapwing**, **Descript** ou **Opus Clip**, des mastodontes qui facturent très cher ce qui devrait être gratuit et qui limitent beaucoup. Subvox est ouvert, transparent, et construit par ceux qui l'utilisent.
>
> C'est un projet solo, bâti commit par commit, parce que je crois que la technologie devrait appartenir à tout le monde. Pas juste à ceux qui parlent anglais.
>
> Ce pipeline est le cœur technique. Le reste, wallets, tokens, économie, vit ailleurs. Ici, c'est la machine à traduire le monde. Libre. Ouvert. À toi.
>
> *Nansou*

---

## 🎯 Features

| Step | Description |
|---|---|
| **⬇️ Download** | Récupère la vidéo depuis X/Twitter, YouTube ou URL directe |
| **🎙️ Transcribe** | Transcription audio via Groq (Whisper), 20+ langues |
| **🌐 Translate** | Traduction LLM (DeepSeek / OpenAI) vers la langue cible |
| **🎬 Burn** | Incrustation des sous-titres dans la vidéo (ffmpeg/libass) |
| **☁️ Upload** | Stockage local ou S3 du résultat final |

**Bonus :** Export VTT/SRT, watermark auto, détection de scènes, analyse de contenu.

---

## 🎬 La pipeline vue par l'utilisateur

```
1. Tu colles un lien vidéo
   │  YouTube, X/Twitter, TikTok, Instagram, Facebook...
   │  Le validateur vérifie en 2 secondes si c'est accessible
   ▼
2. Téléchargement
   │  yt-dlp récupère la vidéo (jusqu'à 4K)
   ▼
3. Transcription audio
   │  Groq Whisper transforme l'audio en texte
   │  Supporte 20+ langues
   ▼
4. Traduction
   │  DeepSeek / OpenAI traduit les sous-titres
   │  Dans la langue de ton choix
   ▼
5. Incrustation
   │  ffmpeg + libass gravent les sous-titres dans la vidéo
   │  Watermark auto, style personnalisable
   ▼
6. Résultat
   │  Vidéo sous-titrée, prête à partager
   │  Export SRT/VTT disponible
```

**Temps total :** 2-5 minutes pour une vidéo de 3 minutes.
**Pas besoin de coder.** Tu colles un lien, tu choisis une langue, tu obtiens une vidéo traduite.

---

## 🏗 Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Frontend   │────▶│   Pipeline  │────▶│   Economy   │
│  Next.js    │◀────│  FastAPI    │◀────│  FastAPI     │
│  :3002      │     │  :8000      │     │  :8001       │
└─────────────┘     └──────┬──────┘     └─────────────┘
                           │                    │
                    ┌──────▼──────┐      ┌──────▼──────┐
                    │   Redis     │      │  PostgreSQL │
                    │  (queue)    │      │  (auth/bill)│
                    └──────┬──────┘      └─────────────┘
                           │
                    ┌──────▼──────┐
                    │   Celery    │
                    │  (worker)   │
                    └─────────────┘
```

**Pipeline** = pure tech (this repo). Calls **Economy** via HTTP for auth.

---

## 🚀 Quick Start

### Avec Docker (recommandé)

```bash
# 1. Clone
git clone https://github.com/Nansouoouu/subvox-pipeline.git
cd subvox-pipeline

# 2. Lancer tout le stack
export GROQ_API_KEY="votre_clé_groq"
export DEEPSEEK_API_KEY="votre_clé_deepseek"
docker compose up -d

# 3. Vérifier
curl http://localhost:8000/health
```

### Sans Docker (dev local)

```bash
# 1. Setup
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. Config
cp .env.example .env
# → Éditer DATABASE_URL, REDIS_URL

# 3. Run
uvicorn backend.main:app --reload --port 8000
```

---

### Traduire les sous-titres via une API Chat Completions

Définissez ces variables sur les workers de traduction puis recréez-les.
Subvox ajoute `/chat/completions` à l’adresse de base.

```bash
export TRANSLATION_PROVIDER=openai_compat
export SRT_BASE_URL=http://127.0.0.1:11434/v1
export SRT_MODEL=qwen2.5:3b
```

Cet exemple suppose qu’Ollama et le modèle sont disponibles dans le même
environnement réseau que le worker. Dans Docker, `127.0.0.1` désigne le conteneur.
Hors boucle locale, utilisez HTTPS. Si vous utilisez déjà Deftrouter, indiquez
`SRT_BASE_URL=https://api.deftrouter.com/v1`, `SRT_MODEL=google-gemini-3-5-flash`
et fournissez une clé dédiée via `SRT_API_KEY` dans l’environnement du worker.

Les fichiers courts et les morceaux de fichiers longs sont envoyés à ce serveur.
Vérifiez que vous pouvez lui confier leur contenu. En cas d’échec, le morceau
original est conservé sans bascule automatique vers un autre fournisseur. Les
appels hébergés peuvent être payants et sont exclus de l’estimation DeepSeek.
La transcription et les résumés conservent leur configuration. Pour revenir au
réglage initial, retirez les quatre variables puis redémarrez les workers. Les
clés en minuscules dans `config.yaml` ont priorité sur les variables.

## 📡 API

| Route | Méthode | Description |
|---|---|---|
| `/jobs/feed` | GET | Dernières traductions publiques |
| `/jobs/{id}/status` | GET | Statut d'un job |
| `/jobs/{id}/subtitles` | GET | Sous-titres générés |
| `/health` | GET | Health check |

L'authentification et la gestion des tokens sont gérées par un service dédié (privé).

---

## 🧩 Stack

| Composant | Technologie |
|---|---|
| API | Python 3.14 / FastAPI |
| Queue | Celery + Redis |
| Video | FFmpeg 7 |
| Transcription | Groq (Whisper) |
> **Note :** Groq offre 2 heures de transcription gratuite par jour. Parfait pour le développement et les petits projets.
| Traduction | DeepSeek / OpenAI |
| DB | PostgreSQL 16 |

---

## 🤝 Contributing

Ce projet est jeune et construit par une seule personne. Toute contribution est la bienvenue :

- **Issues** : signale un bug, propose une feature
- **PRs** : code, docs, tests, tout est bon à prendre
- **Discussions** : partage ton cas d'usage

Le pipeline est **100% open-source** (MIT). La couche économique (wallets, tokens) reste privée pour des raisons de sécurité.

---

## 🙏 Remerciements

Subvox Pipeline s'appuie sur des projets open-source essentiels :

[yt-dlp](https://github.com/yt-dlp/yt-dlp) · [Groq](https://groq.com) · [DeepSeek](https://deepseek.com) · [OpenAI](https://openai.com) · [FFmpeg](https://ffmpeg.org) · [FastAPI](https://fastapi.tiangolo.com) · [Celery](https://docs.celeryq.dev) · [Redis](https://redis.io) · [PostgreSQL](https://postgresql.org)

---

## 📄 License

MIT,  fait avec ❤️ par [Nansou](https://github.com/Nansouoouu)
