#!/usr/bin/env python3
"""Build src/data/site.json from the versioned content snapshot.

Sources:
  content/profile.yaml  (copy of profile/base/profile.yaml)
  content/projects.yaml (copy of profile/base/projects.yaml + site-specific fields)
  content/media.yaml    (screenshots, flags, short titles, featured flags)

Run: python3 scripts/sync_data.py
"""
from __future__ import annotations

import json
import os
import re
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

# Meta-notes from the working profile base that must never be published
EDITORIAL_NOTE = re.compile(r"(уточнить|восстановить описание|в каталоге проектов отсутствует)", re.IGNORECASE)
CONTENT = ROOT / "content"
PUBLIC = ROOT / "public"
OUT = ROOT / "src" / "data" / "site.json"

# ---------------------------------------------------------------- tech labels

TAG_LABELS = {
    "1c": "1С",
    "Bees with machine guns": "Bees with machine guns",
    "Delphi": "Delphi",
    "IoT": "IoT",
    "SNMP": "SNMP",
    "actionhero": "ActionHero",
    "aeroflotAPI": "Aeroflot API",
    "amazonec2API": "Amazon EC2 API",
    "amazons3": "Amazon S3",
    "angular": "Angular",
    "antmediaAPI": "Ant Media",
    "apacheBenchmark": "Apache Benchmark",
    "apollographql": "Apollo GraphQL",
    "asterisk": "Asterisk PBX",
    "awslambda": "AWS Lambda",
    "backbone": "Backbone.js",
    "bash": "Bash",
    "bootstrap": "Bootstrap",
    "c": "C",
    "c++": "C++",
    "ci-cd": "CI/CD",
    "cliUtils": "CLI utilities",
    "cloudflare": "Cloudflare",
    "codebase": "CodeBase",
    "codeigniter": "CodeIgniter",
    "crm API": "CRM API",
    "css": "CSS",
    "cucumber": "Cucumber",
    "d3": "D3",
    "dBase3": "dBase III",
    "django": "Django",
    "docker": "Docker",
    "docker-swarm": "Docker Swarm",
    "drupal": "Drupal",
    "elasticsearch": "Elasticsearch",
    "express": "Express",
    "facebookAPI": "Facebook API",
    "ffmpeg": "FFmpeg",
    "freebsd": "FreeBSD",
    "git": "Git",
    "gitlab": "GitLab",
    "google auth API": "Google Auth API",
    "google docs API": "Google Docs API",
    "googleAPI": "Google API",
    "grafana": "Grafana",
    "graphql": "GraphQL",
    "graylog": "Graylog",
    "grunt": "Grunt",
    "handlebars": "Handlebars",
    "hasura": "Hasura",
    "helm": "Helm",
    "hrm API": "HRM API",
    "html": "HTML",
    "imageMagic": "ImageMagick",
    "instagramAPI": "Instagram API",
    "ionic": "Ionic",
    "jasmine": "Jasmine",
    "jenkins": "Jenkins",
    "jest": "Jest",
    "jquery": "jQuery",
    "js": "JavaScript",
    "k8s": "Kubernetes",
    "kafka": "Kafka",
    "koa": "Koa",
    "kubernetes": "Kubernetes",
    "laravel": "Laravel",
    "leaflet": "Leaflet",
    "less": "Less",
    "llm": "LLM",
    "lua": "Lua",
    "magento": "Magento",
    "mailchimpAPI": "Mailchimp API",
    "mapboxAPI": "Mapbox API",
    "mercurial": "Mercurial",
    "mongodb": "MongoDB",
    "mssql": "MS SQL",
    "mysql": "MySQL",
    "nestjs": "NestJS",
    "nginx": "Nginx",
    "nodejs": "Node.js",
    "paypalAPI": "PayPal API",
    "php": "PHP",
    "plaidAPI": "Plaid API",
    "postgresql": "PostgreSQL",
    "prometheus": "Prometheus",
    "protractor": "Protractor",
    "pug": "Pug",
    "python": "Python",
    "qiwiAPI": "QIWI API",
    "rabbitmq": "RabbitMQ",
    "ramda": "Ramda",
    "react": "React",
    "redis": "Redis",
    "redmineAPI": "Redmine API",
    "redux": "Redux",
    "reduxsaga": "Redux Saga",
    "ruby": "Ruby",
    "rubyonrails": "Ruby on Rails",
    "rxjs": "RxJS",
    "sails": "Sails.js",
    "sass": "Sass",
    "sentry": "Sentry",
    "socketIo": "Socket.IO",
    "stripeAPI": "Stripe API",
    "svg": "SVG",
    "svn": "SVN",
    "symfony": "Symfony",
    "tailwindcss": "Tailwind CSS",
    "telephony": "Телефония / АТС",
    "ts": "TypeScript",
    "tts": "TTS (LLM)",
    "turbovision": "Turbo Vision",
    "twilioAPI": "Twilio API",
    "twitterAPI": "Twitter API",
    "underscore": "Underscore.js",
    "vagrant": "Vagrant",
    "vue": "Vue",
    "wordpress": "WordPress",
    "zammad": "Zammad",
}

TAG_ICON_ALIASES = {
    "ci-cd": "githubactions.svg",
    "docker-swarm": "docker.svg",
    "k8s": "kubernetes.svg",
    "apollographql": "apollographql.svg",
}

# ------------------------------------------------------------ content wiring

FEATURED_OVERRIDES = None  # taken from media.yaml

SCREENS = {f for f in os.listdir(PUBLIC / "img" / "screens") if not f.startswith(".")}
ICON_FILES = {
    f.lower(): f
    for f in os.listdir(PUBLIC / "img" / "icons")
    if (PUBLIC / "img" / "icons" / f).is_file()
}

CERT_IMAGES = [
    ("TypeScript Map in Practice", "codesignal-ts-map.png"),
    ("Intro to GraphQL with Apollo Server 4", "codesignal-graphql-path.png"),
    ("Advanced GraphQL Data Patterns", "codesignal-graphql-patterns.png"),
    ("GraphQL Mutations and Advanced Apollo Server", "codesignal-graphql-mutations.png"),
    ("Introduction to GraphQL and Apollo Server", "codesignal-graphql-intro.png"),
    ("Multidimensional Arrays", "codesignal-arrays.png"),
    ("Building a Personal Tutor Service", "codesignal-deepseek-tutor.png"),
    ("Advanced Interview Prep for Senior Engineers", "codesignal-interview-prep.png"),
    ("Querying and Session Management with DeepSeek", "codesignal-deepseek-querying.png"),
    ("Introduction to NFTs", "upgrad-nft.jpeg"),
    ("Data Visualization", "fcc-data-viz.png"),
    ("Legacy JavaScript", "fcc-js-algorithms.png"),
    ("Front-End Development Libraries", "fcc-frontend-libraries.png"),
    ("Source Control for Test Automation", "tau-git.png"),
    ("Exploring Docker", "mindluster-docker.jpg"),
    ("Программирование на Python", "stepik-python.png"),
    ("Legacy Front-End Developer", "fcc-legacy-frontend.png"),
    ("M101JS", "legacy_cu_mongo.png"),
]

SKILL_GROUP_TITLES = {
    "languages": {"ru": "Языки", "en": "Languages"},
    "backend": {"ru": "Backend", "en": "Backend"},
    "frontend": {"ru": "Frontend", "en": "Frontend"},
    "databases": {"ru": "Базы данных", "en": "Databases"},
    "orm_and_data_tools": {"ru": "ORM и данные", "en": "ORM & data tools"},
    "messaging_and_streaming": {"ru": "Очереди и стриминг", "en": "Messaging & streaming"},
    "devops_and_cloud": {"ru": "DevOps и облака", "en": "DevOps & cloud"},
    "testing": {"ru": "Тестирование", "en": "Testing"},
    "process_and_tools": {"ru": "Процессы и инструменты", "en": "Process & tools"},
    "legacy_and_domain": {"ru": "Legacy и домены", "en": "Legacy & domains"},
}

EN_EXPERIENCE = {
    "cirus": {
        "summary": "Backend Team Lead: smart home / residential complex management platform for the Greenwood developer (from 2 buildings to 13 complexes, ~5,000 apartments); Avtovsyo auto parts online store (~100,000 SKUs); request & ticketing system for residential complexes (~50,000 apartments subscriber base).",
        "highlights": [
            "Smart home / residential complex management platform: grew from 2 buildings in one complex to 13 complexes (~5,000 apartments); integration of engineering and low-current equipment, parking management system and integration with Greenwood developer accounting.",
            "Avtovsyo auto parts online store: catalogue of ~100,000 items (Node.js, NestJS, Vue, Docker Swarm, Elasticsearch, CI/CD).",
            "Residential complex request & ticketing system (separate project): implementation and customization based on Zammad, PBX integration, automatic ticket registration and notification management with voice messages delivered before the call is answered (e.g. repair works, hot water outages); subscriber base ~50,000 apartments.",
            "Full product lifecycle: communicating with clients and identifying requirements and processes → architecture and solution design → development → deployment to cloud infrastructure → monitoring and user support.",
            "Stack: Node.js, NestJS, Vue, Kubernetes, Docker Swarm, Elasticsearch, CI/CD.",
        ],
    },
    "atlas": {
        "summary": "Call-center automation and data exchange system with the Ministry of Internal Affairs of Belarus for a passenger transportation service.",
        "highlights": [
            "Call-center automation: implementation of a passenger feedback collection and analysis system integrated with telephony.",
            "Development and implementation of a data exchange system with the Ministry of Internal Affairs of Belarus for prompt information exchange and passenger flow monitoring.",
        ],
    },
    "potok_digital": {
        "summary": "Investment platform: support and development of a monolithic Node.js application for lending functionality, migrating legacy code to TypeScript, Vue frontend.",
        "highlights": [
            "Support of the monolithic Node.js application responsible for the lending functionality of the investment platform (team of 6).",
            "Migrating legacy JavaScript code to TypeScript, developing and shipping new features, updating existing and writing new tests.",
            "Delivering related Vue frontend tasks to reduce feature time-to-market.",
            "Automated tests (Jest), code review, CI/CD, Docker Swarm, two-week sprints.",
        ],
    },
    "sollers": {
        "summary": "B2B/B2C car leasing platform for dealerships: tariff calculation, messaging, integration with Java backend and Camunda.",
        "highlights": [
            "Developed a tariff and payment schedule calculation service for leasing (Node.js / Vue / PostgreSQL).",
            "Developed a messaging module between dealer support teams and end users (Node.js / Socket.io / PostgreSQL).",
            "Integration with the Java backend via REST and Camunda pipelines; participated in designing and implementing BPMN schemes.",
            "Partial Vue frontend work; Agile, CI/CD, Kubernetes/Helm.",
        ],
    },
    "black_horse_team": {
        "summary": "Full-cycle web development: more than five projects — from refactoring and improvements to greenfield development, including video hosting, streaming, IoT monitoring and hardware integrations.",
        "highlights": [
            "Delivered more than five projects of various complexity: MagicFlix thematic video hosting, Rhino mobile streaming platform, Media Morph batch video processing service, remote printer monitoring system (IoT), Novi referral platform, unified hardware control API.",
            "Full cycle: from business goal discovery and architecture design to iteration/task breakdown, development, manual and automated testing.",
            "Separating architecture review from task-level code review, static code analysis and strict linting, Scrum, CI/CD.",
        ],
    },
    "speed_and_functions": {
        "summary": "Over 20 projects on LAMP and MEAN stacks; mentoring, architecture, code review, and introduction of corporate static code analysis.",
        "highlights": [
            "Participated in 20+ projects on LAMP, MEAN and other stacks.",
            "Mentored and trained junior JavaScript developers.",
            "Agile processes: Daily Scrum, Backlog Grooming, Sprint Planning, Sprint Review, Retrospectives, Planning Poker.",
            "Architecture design and code review; introduced static code quality analysis and established it as a corporate rule.",
            "Communication with non-technical stakeholders: project owners, managers, business analysts, account managers, UI/UX designers.",
            "Optimized the company's claims/complaints handling process.",
        ],
    },
    "ameria": {
        "summary": "Internal corporate products based on TYPO3 and a parking booking system for Frankfurt airport.",
        "highlights": [
            "Worked on internal corporate client products based on TYPO3 CMS (Germany).",
            "Parking booking system for Frankfurt airport parking lots (PHP / Symfony / MySQL / SOAP / PHPUnit / Jenkins).",
        ],
    },
    "newvision": {
        "summary": "SEO-oriented startups: MVC applications on LAMP/OOP/TDD, Agile adoption and pair programming.",
        "highlights": [
            "Architecture and development of MVC applications using OOP and TDD on the LAMP stack.",
            "Design and code reviews to ensure best practices and high product quality.",
            "Agile experiments: invited an Agile coach and successfully adopted the approach in day-to-day processes; pair programming for knowledge sharing.",
            "Projects: internet traffic exchange, SEO toolset, Forumok marketing service, video processing service, traffic bot detector.",
        ],
    },
    "qp_crimea": {
        "summary": "FMCG distribution: operational strategy, business processes and distribution systems, warehouse, logistics, analytics.",
        "highlights": [
            "Developed and implemented operational strategy, business processes and systems for distribution: order processing, warehouse, inventory management, logistics and transport.",
            "Implemented analytical tools and systems based on operational data: operations monitoring, inefficiency detection, optimization.",
            "Automated supplier relationships and customer commodity lending.",
        ],
    },
    "bg_group": {
        "summary": "Business process optimization for a trading enterprise and development of accounting systems.",
        "highlights": [
            "Optimized enterprise business processes, developed and maintained accounting systems, consolidated primary documents and reporting, designed architecture.",
            "Opened new branches: launched the system, trained staff.",
            "Developed and implemented visual optimization of delivery routes and truck loading.",
        ],
    },
    "koktebel": {
        "summary": "Implementation of a production management system and electronic document flow at a winery.",
        "highlights": [
            "Launched and implemented a production management and electronic document flow system, customization and support, integration with accounting, staff training.",
        ],
    },
    "palas": {
        "summary": "Customization and support of the accounting system for a retail chain.",
        "highlights": [
            "Customization and support of the accounting system in retail for a supermarket chain.",
        ],
    },
    "pioner": {
        "summary": "Adapting software to wholesale trade business processes.",
        "highlights": [
            "Developed and adapted software to the enterprise's wholesale business processes.",
            "Connected new branches to the consolidated trade and accounting system.",
            "Integrated fiscal equipment.",
        ],
    },
    "skynet": {
        "summary": "Server administration and internet traffic accounting system.",
        "highlights": [
            "Server administration.",
            "Developed a centralized internet traffic accounting and management system (FreeBSD, bash, awk, sed, ipfw): enabling paid time, traffic accounting, receipt printing, statistics and daily/monthly reports.",
        ],
    },
    "oup_ukraine": {
        "summary": "IT, accounting, logistics and business optimization; 1C implementation.",
        "highlights": [
            "Implemented 1C, which cut development time dramatically compared to C++/Delphi products.",
            "Projects: travel expense accounting program (C), order processing and warehouse accounting system (1C).",
            "Automated accounting and warehouse operations for a small trading company (C++, Delphi, 1C, FreeBSD).",
        ],
    },
    "rivc_health": {
        "summary": "Development and implementation of a Chernobyl accident victims registry, automation of healthcare institutions.",
        "highlights": [
            "Developed and implemented a Chernobyl accident victims registry: database schema, operator workstation, weekly data transfer to Kyiv via UUPC and dial-up.",
            "Developed the 'Menu-Layout' program for menu planning and food purchasing volumes in the Ministry of Health sanatoriums (1995–1997).",
            "Maintained and supported statistical and accounting systems; implemented accounting systems in Crimean healthcare institutions (FoxPro/C++).",
        ],
    },
}

EN_EDUCATION = {
    "institution": "Vernadsky Taurida National University",
    "city": "Simferopol",
    "faculty": "Faculty of Economics, Department of Finance and Credit",
    "degree": "Specialist",
    "field": "Finance and Credit",
}


def clean_text(value):
    if value is None:
        return None
    return re.sub(r"\s+", " ", str(value)).strip()


def tag_label(tag: str) -> str:
    return TAG_LABELS.get(tag, tag[:1].upper() + tag[1:] if tag else tag)


def tag_icon(tag: str):
    if tag in TAG_ICON_ALIASES:
        return TAG_ICON_ALIASES[tag]
    candidates = [tag.lower() + ".svg", tag.lower()]
    for c in candidates:
        if c in ICON_FILES:
            return ICON_FILES[c]
    return None


def load_yaml(name: str):
    with open(CONTENT / name, encoding="utf-8") as f:
        return yaml.safe_load(f)


def build_projects():
    doc = load_yaml("projects.yaml")
    media = load_yaml("media.yaml")["projects"]
    projects = []
    tech_count = {}
    for p in doc["projects"]:
        key = p["key"]
        if key == "ed_tnu":
            continue
        m = media.get(key, {})
        stack = list(p.get("stack") or [])
        for t in stack:
            tech_count[t] = tech_count.get(t, 0) + 1
        screens = [s for s in m.get("screens", []) if s in SCREENS]
        start = p.get("from")
        end = p.get("to")
        from_year = int(start[:4]) if start else 0
        to_year = int(end[:4]) if end else None
        projects.append({
            "key": key,
            "group": p.get("group") or "",
            "title": {"ru": clean_text(p.get("title_ru")), "en": clean_text(p.get("title_en") or p.get("title_ru"))},
            "description": {"ru": clean_text(p.get("description_ru")), "en": clean_text(p.get("description_en") or p.get("description_ru"))},
            "stack": stack,
            "from": start,
            "to": end,
            "fromYear": from_year,
            "toYear": to_year,
            "current": end is None,
            "url": p.get("url"),
            "short": m.get("short") or p.get("title_ru", "")[:24],
            "country": m.get("country") or "ru",
            "screens": screens,
            "featured": bool(m.get("featured")),
            "needsReview": bool(p.get("needs_review")),
        })
    # sort recent first for CV, chronological for explorer
    projects.sort(key=lambda x: (x["fromYear"], x["title"]["ru"]))
    return projects, tech_count


def build_technologies(tech_count):
    out = {}
    for tag, count in sorted(tech_count.items(), key=lambda kv: (-kv[1], tag_label(kv[0]).lower())):
        out[tag] = {
            "tag": tag,
            "label": tag_label(tag),
            "count": count,
            "icon": tag_icon(tag),
        }
    return out


def build_certifications(profile):
    items = []
    for c in profile["certifications"]:
        title = c.get("title") or ""
        img = None
        for needle, filename in CERT_IMAGES:
            if needle.lower() in title.lower():
                img = filename
                break
        items.append({
            "date": c.get("date") or "",
            "issuer": c.get("issuer") or "",
            "title": title,
            "url": c.get("url"),
            "image": img,
        })
    # RabbitMQ course certificate (assets were in the old repo, not in profile.yaml)
    items.append({
        "date": "2023-08-16",
        "issuer": "Course certificate",
        "title": "RabbitMQ course",
        "url": None,
        "image": "legacy_cu_ml_rabbit_mq.png",
    })
    items.sort(key=lambda x: x["date"] or "", reverse=True)
    return items


def build_experience(profile):
    exps = []
    for e in profile["experience"]:
        eid = e["id"]
        if eid == "agrovnedrenie":
            continue
        if eid == "oup_ukraine":
            e = dict(e)
            e["company"] = {
                "ru": "Представительство Oxford University Press в Украине / «Агровнедрение»",
                "en": "Oxford University Press representative office in Ukraine / Agrovnedrenie",
            }
            e["position"] = {"ru": "IT-специалист / разработчик", "en": "IT Specialist / Developer"}
            e["end"] = "2001-07"
        en = EN_EXPERIENCE.get(eid, {})
        location = re.sub(r"\s*\(уточнить[^)]*\)", "", e.get("location") or "").strip()
        ru_highlights = [
            clean_text(x)
            for x in (e.get("highlights") or [])
            if not EDITORIAL_NOTE.search(x or "")
        ]
        exps.append({
            "id": eid,
            "tier": e.get("tier") or "earlier",
            "company": e["company"],
            "position": e["position"],
            "location": location,
            "start": e.get("start"),
            "end": e.get("end"),
            "current": bool(e.get("current")),
            "parallel": bool(e.get("parallel")),
            "parallelNote": e.get("parallel_note") or "",
            "url": e["company"].get("url"),
            "summary": {"ru": clean_text(e.get("summary")), "en": en.get("summary") or clean_text(e.get("summary"))},
            "highlights": {
                "ru": ru_highlights,
                "en": [
                    clean_text(x)
                    for x in (en.get("highlights") or ru_highlights)
                    if not EDITORIAL_NOTE.search(x or "")
                ],
            },
            "stack": e.get("stack") or [],
        })
    return exps


def main():
    profile = load_yaml("profile.yaml")
    projects, tech_count = build_projects()
    technologies = build_technologies(tech_count)

    identity = profile["identity"]
    contacts = profile["contacts"]
    positioning = profile["positioning"]
    location = identity["location"]

    skills = []
    for key, items in profile["skills"].items():
        if not isinstance(items, list):
            continue
        skills.append({
            "key": key,
            "title": SKILL_GROUP_TITLES.get(key, {"ru": key, "en": key}),
            "items": items,
        })

    education = []
    for ed in profile.get("education", []):
        education.append({
            "institution": {"ru": ed.get("institution"), "en": EN_EDUCATION.get("institution")},
            "city": {"ru": ed.get("city"), "en": EN_EDUCATION.get("city")},
            "faculty": {"ru": ed.get("faculty"), "en": EN_EDUCATION.get("faculty")},
            "degree": {"ru": ed.get("degree"), "en": EN_EDUCATION.get("degree")},
            "field": {"ru": ed.get("field"), "en": EN_EDUCATION.get("field")},
            "start": ed.get("start"),
            "end": ed.get("end"),
        })

    ai = profile.get("ai") or {}
    ai_block = {
        "summary": {
            "ru": clean_text(ai.get("summary")),
            "en": "I use AI assistants in development, code review and task automation; implemented a production LLM-based text-to-speech (TTS) module for voice notifications in the ticketing system (Zammad + PBX); have hands-on training with the DeepSeek API (CodeSignal learning projects, 2025).",
        },
        "tools": ai.get("tools") or [],
        "production": ai.get("production") or [],
        "learningProjects": ai.get("learning_projects") or [],
    }

    data = {
        "meta": {
            "built": date.today().isoformat(),
            "projectsCount": len(projects),
            "siteUrl": "https://andrewb76.github.io/cv/",
            "source": "profile/base (profile.yaml, projects.yaml) + assets from github.com/andrewb76/cv",
        },
        "identity": {
            "name": {"ru": identity.get("short_name_ru") or identity.get("full_name_ru"), "en": identity.get("full_name_en")},
            "fullName": {"ru": identity.get("full_name_ru"), "en": identity.get("full_name_en")},
            "location": {"ru": location.get("city"), "en": "Simferopol"},
            "country": {"ru": location.get("country"), "en": "Russia"},
            "remote": {"ru": "удалённо", "en": "remote"},
        },
        "positioning": {
            "headline": {
                "ru": "Backend Team Lead / Senior Backend Engineer (Node.js · NestJS · TypeScript)",
                "en": "Backend Team Lead / Senior Backend Engineer (Node.js · NestJS · TypeScript)",
            },
            "summary": {
                "ru": clean_text(positioning.get("summary_ru")),
                "en": clean_text(positioning.get("summary_en")),
            },
            "primaryStack": positioning.get("resume_priority_stack", {}).get("primary", []),
        },
        "contacts": {
            "phone": contacts.get("phone"),
            "email": contacts.get("email"),
            "telegram": contacts.get("telegram"),
            "telegramLabel": "t.me/andrewb76",
            "github": contacts.get("github"),
            "githubLabel": "github.com/andrewb76",
            "website": contacts.get("website") or "https://andrewb76.github.io/cv/",
            "portfolio": contacts.get("portfolio") or "https://andrewb76.github.io/cv/projects",
            "download": "cv/Butov_Andrey_CV_2026_ru.pdf",
        },
        "languages": [
            {"ru": "Русский — Native", "en": "Russian — Native"},
            {"ru": "Английский — UpperIntermediate", "en": "English — Upper Intermediate"},
        ],
        "ai": ai_block,
        "skills": skills,
        "education": education,
        "experience": build_experience(profile),
        "certifications": build_certifications(profile),
        "projects": projects,
        "technologies": technologies,
        "years": list(range(min(p["fromYear"] for p in projects if p["fromYear"]), max([p["toYear"] or 2026 for p in projects] + [2026]) + 1)),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(projects)} projects, {len(technologies)} tech tags, "
          f"{len(data['experience'])} jobs, {len(data['certifications'])} certificates")


if __name__ == "__main__":
    main()
