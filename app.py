from flask import Flask, request
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from markupsafe import escape
import requests

app = Flask(__name__)


def page_template(content):
    return f"""
    <!DOCTYPE html>
    <html lang="da">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <title>Julius Site Inspector</title>
        <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop stop-color='%238b5cf6'/><stop offset='1' stop-color='%232563eb'/></linearGradient></defs><rect width='100' height='100' rx='24' fill='url(%23g)'/><path d='M57 12 28 56h20l-6 32 30-46H52z' fill='white'/></svg>">

        <style>
            * {{
                box-sizing: border-box;
            }}

            body {{
                margin: 0;
                min-height: 100vh;
                font-family: Arial, Helvetica, sans-serif;
                color: white;
                background:
                    radial-gradient(circle at 15% 20%, rgba(124, 58, 237, 0.45), transparent 32%),
                    radial-gradient(circle at 85% 25%, rgba(37, 99, 235, 0.35), transparent 32%),
                    radial-gradient(circle at 50% 90%, rgba(236, 72, 153, 0.22), transparent 35%),
                    #050816;
            }}

            body::before {{
                content: "";
                position: fixed;
                inset: 0;
                background-image:
                    linear-gradient(rgba(255,255,255,0.025) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(255,255,255,0.025) 1px, transparent 1px);
                background-size: 45px 45px;
                pointer-events: none;
            }}

            .orb {{
                position: fixed;
                border-radius: 50%;
                filter: blur(20px);
                opacity: 0.5;
                pointer-events: none;
                animation: float 7s ease-in-out infinite;
            }}

            .orb-one {{
                width: 220px;
                height: 220px;
                background: #7c3aed;
                top: 8%;
                left: 4%;
            }}

            .orb-two {{
                width: 190px;
                height: 190px;
                background: #2563eb;
                right: 6%;
                bottom: 8%;
                animation-delay: 2s;
            }}

            @keyframes float {{
                0%, 100% {{
                    transform: translateY(0);
                }}

                50% {{
                    transform: translateY(-25px);
                }}
            }}

            .page {{
                position: relative;
                z-index: 2;
                min-height: 100vh;
                padding: 35px 20px;
            }}

            .shell {{
                width: 100%;
                max-width: 1000px;
                margin: auto;
            }}

            .topbar {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 24px;
            }}

            .brand {{
                display: flex;
                align-items: center;
                gap: 12px;
                font-weight: bold;
            }}

            .brand-icon {{
                width: 44px;
                height: 44px;
                display: grid;
                place-items: center;
                border-radius: 14px;
                background: linear-gradient(135deg, #8b5cf6, #2563eb);
                box-shadow: 0 0 25px rgba(124, 58, 237, 0.55);
                font-size: 21px;
            }}

            .online {{
                padding: 9px 14px;
                border-radius: 999px;
                border: 1px solid rgba(255, 255, 255, 0.13);
                background: rgba(255, 255, 255, 0.06);
                color: #cbd5e1;
                font-size: 13px;
            }}

            .dot {{
                display: inline-block;
                width: 8px;
                height: 8px;
                border-radius: 50%;
                margin-right: 7px;
                background: #22c55e;
                box-shadow: 0 0 12px #22c55e;
            }}

            .card {{
                position: relative;
                overflow: hidden;
                padding: 50px;
                border-radius: 30px;
                border: 1px solid rgba(255, 255, 255, 0.13);
                background: rgba(15, 23, 42, 0.74);
                backdrop-filter: blur(22px);
                box-shadow: 0 30px 80px rgba(0, 0, 0, 0.45);
            }}

            .badge {{
                display: inline-block;
                padding: 8px 13px;
                margin-bottom: 20px;
                border-radius: 999px;
                background: rgba(139, 92, 246, 0.14);
                border: 1px solid rgba(167, 139, 250, 0.28);
                color: #ddd6fe;
                font-size: 13px;
                font-weight: bold;
                letter-spacing: 0.5px;
            }}

            h1 {{
                margin: 0;
                max-width: 800px;
                font-size: clamp(42px, 7vw, 72px);
                line-height: 1;
                letter-spacing: -3px;
            }}

            h2 {{
                margin-top: 0;
            }}

            .gradient-text {{
                background: linear-gradient(90deg, #c4b5fd, #60a5fa, #f472b6);
                background-size: 200%;
                background-clip: text;
                -webkit-background-clip: text;
                color: transparent;
                animation: gradient 5s linear infinite;
            }}

            @keyframes gradient {{
                from {{
                    background-position: 0%;
                }}

                to {{
                    background-position: 200%;
                }}
            }}

            .description {{
                max-width: 680px;
                margin-top: 22px;
                color: #aebbd0;
                font-size: 18px;
                line-height: 1.7;
            }}

            .form-box {{
                display: flex;
                gap: 10px;
                margin-top: 34px;
                padding: 9px;
                border-radius: 18px;
                border: 1px solid rgba(255, 255, 255, 0.11);
                background: rgba(255, 255, 255, 0.055);
            }}

            input {{
                flex: 1;
                min-width: 0;
                padding: 17px 18px;
                border: none;
                outline: none;
                background: transparent;
                color: white;
                font-size: 16px;
            }}

            input::placeholder {{
                color: #64748b;
            }}

            button {{
                padding: 16px 25px;
                border: none;
                border-radius: 13px;
                background: linear-gradient(135deg, #8b5cf6, #2563eb);
                box-shadow: 0 12px 30px rgba(79, 70, 229, 0.35);
                color: white;
                font-weight: bold;
                font-size: 15px;
                cursor: pointer;
                transition: 0.2s;
            }}

            button:hover {{
                transform: translateY(-2px);
                box-shadow: 0 16px 40px rgba(79, 70, 229, 0.55);
            }}

            .features {{
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 14px;
                margin-top: 30px;
            }}

            .feature,
            .result-item {{
                padding: 19px;
                border-radius: 17px;
                border: 1px solid rgba(255, 255, 255, 0.08);
                background: rgba(255, 255, 255, 0.04);
            }}

            .feature-icon {{
                margin-bottom: 10px;
                font-size: 23px;
            }}

            .feature strong {{
                display: block;
                margin-bottom: 6px;
            }}

            .feature span {{
                color: #94a3b8;
                font-size: 13px;
                line-height: 1.5;
            }}

            .score-section {{
                display: flex;
                align-items: center;
                gap: 25px;
                margin-top: 30px;
                padding: 25px;
                border-radius: 22px;
                background: linear-gradient(
                    135deg,
                    rgba(37, 99, 235, 0.15),
                    rgba(124, 58, 237, 0.15)
                );
                border: 1px solid rgba(139, 92, 246, 0.25);
            }}

            .score-circle {{
                flex-shrink: 0;
                width: 125px;
                height: 125px;
                display: grid;
                place-items: center;
                border-radius: 50%;
                background:
                    radial-gradient(circle, #111827 57%, transparent 59%),
                    conic-gradient(#8b5cf6, #3b82f6, #ec4899, #8b5cf6);
                box-shadow: 0 0 35px rgba(124, 58, 237, 0.35);
            }}

            .score-number {{
                text-align: center;
                font-size: 31px;
                font-weight: bold;
            }}

            .score-number small {{
                display: block;
                color: #94a3b8;
                font-size: 12px;
            }}

            .result-grid {{
                display: grid;
                grid-template-columns: repeat(2, 1fr);
                gap: 14px;
                margin-top: 25px;
            }}

            .result-label {{
                margin-bottom: 8px;
                color: #94a3b8;
                font-size: 13px;
            }}

            .result-value {{
                color: white;
                line-height: 1.5;
                word-break: break-word;
            }}

            .good {{
                color: #4ade80;
            }}

            .warning {{
                color: #facc15;
            }}

            .bad {{
                color: #fb7185;
            }}

            .full-width {{
                grid-column: 1 / -1;
            }}

            .back-button {{
                display: inline-block;
                margin-top: 25px;
                padding: 13px 18px;
                border-radius: 12px;
                border: 1px solid rgba(255, 255, 255, 0.13);
                background: rgba(255, 255, 255, 0.055);
                color: white;
                text-decoration: none;
            }}

            footer {{
                margin-top: 22px;
                text-align: center;
                color: #64748b;
                font-size: 13px;
            }}

            @media (max-width: 700px) {{
                .card {{
                    padding: 32px 22px;
                }}

                .topbar {{
                    align-items: flex-start;
                    flex-direction: column;
                    gap: 12px;
                }}

                .form-box {{
                    flex-direction: column;
                }}

                button {{
                    width: 100%;
                }}

                .features,
                .result-grid {{
                    grid-template-columns: 1fr;
                }}

                .full-width {{
                    grid-column: auto;
                }}

                .score-section {{
                    flex-direction: column;
                    text-align: center;
                }}

                h1 {{
                    letter-spacing: -2px;
                }}
            }}
        </style>
    </head>

    <body>
        <div class="orb orb-one"></div>
        <div class="orb orb-two"></div>

        <div class="page">
            <div class="shell">

                <div class="topbar">
                    <div class="brand">
                        <div class="brand-icon">⚡</div>
                        <span>Julius Site Inspector</span>
                    </div>

                    <div class="online">
                        <span class="dot"></span>
                        System online
                    </div>
                </div>

                {content}

                <footer>
                    Designet og udviklet af Julius Davies
                </footer>

            </div>
        </div>
    </body>
    </html>
    """


def analyse_website(website):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/125 Safari/537.36"
        )
    }

    response = requests.get(
        website,
        headers=headers,
        timeout=12,
        allow_redirects=True
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Titel
    title = soup.title.get_text(strip=True) if soup.title else ""
    title_length = len(title)

    # H1
    h1_tags = soup.find_all("h1")
    h1_count = len(h1_tags)
    first_h1 = h1_tags[0].get_text(" ", strip=True) if h1_tags else ""

    # Metabeskrivelse
    meta_tag = soup.find("meta", attrs={"name": "description"})
    meta_description = (
        meta_tag.get("content", "").strip()
        if meta_tag
        else ""
    )
    meta_length = len(meta_description)

    # Billeder og alt-tekst
    images = soup.find_all("img")
    image_count = len(images)

    missing_alt = 0

    for image in images:
        alt_text = image.get("alt")

        if alt_text is None or not alt_text.strip():
            missing_alt += 1

    # Canonical
    canonical_tag = soup.find("link", attrs={"rel": "canonical"})
    canonical = (
        canonical_tag.get("href", "").strip()
        if canonical_tag
        else ""
    )

    # Links
    link_tags = soup.find_all("a", href=True)
    checked_links = 0
    working_links = 0
    broken_links = 0

    checked_addresses = set()

    for link in link_tags:
        if checked_links >= 10:
            break

        href = link.get("href", "").strip()

        if (
            not href
            or href.startswith("#")
            or href.startswith("mailto:")
            or href.startswith("tel:")
            or href.startswith("javascript:")
        ):
            continue

        link_address = urljoin(response.url, href)

        if link_address in checked_addresses:
            continue

        checked_addresses.add(link_address)
        checked_links += 1

        try:
            link_response = requests.get(
                link_address,
                headers=headers,
                timeout=5,
                allow_redirects=True
            )

            if link_response.status_code < 400:
                working_links += 1
            else:
                broken_links += 1

        except requests.exceptions.RequestException:
            broken_links += 1

    # SEO-score
    score = 0

    if title:
        score += 15

    if 30 <= title_length <= 60:
        score += 10

    if h1_count == 1:
        score += 15
    elif h1_count > 0:
        score += 7

    if meta_description:
        score += 15

    if 120 <= meta_length <= 160:
        score += 10

    if image_count == 0 or missing_alt == 0:
        score += 10
    elif missing_alt < image_count:
        score += 5

    if canonical:
        score += 10

    if response.url.startswith("https://"):
        score += 10

    if broken_links == 0:
        score += 5

    return {
        "final_url": response.url,
        "status_code": response.status_code,
        "title": title,
        "title_length": title_length,
        "h1_count": h1_count,
        "first_h1": first_h1,
        "meta_description": meta_description,
        "meta_length": meta_length,
        "image_count": image_count,
        "missing_alt": missing_alt,
        "canonical": canonical,
        "https": response.url.startswith("https://"),
        "checked_links": checked_links,
        "working_links": working_links,
        "broken_links": broken_links,
        "score": score
    }


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        website = request.form.get("website", "").strip()

        if not website.startswith(("http://", "https://")):
            website = "https://" + website

        try:
            result = analyse_website(website)

            safe_url = escape(result["final_url"])
            safe_title = escape(result["title"] or "Ingen titel fundet")
            safe_h1 = escape(result["first_h1"] or "Ingen H1 fundet")
            safe_meta = escape(
                result["meta_description"]
                or "Ingen metabeskrivelse fundet"
            )
            safe_canonical = escape(
                result["canonical"]
                or "Ingen canonical fundet"
            )

            https_text = "Ja ✓" if result["https"] else "Nej"
            https_class = "good" if result["https"] else "bad"

            title_class = "good" if result["title"] else "bad"
            h1_class = "good" if result["h1_count"] == 1 else "warning"
            meta_class = "good" if result["meta_description"] else "bad"
            alt_class = "good" if result["missing_alt"] == 0 else "warning"
            link_class = "good" if result["broken_links"] == 0 else "bad"

            if result["score"] >= 80:
                score_message = "Stærkt resultat! Hjemmesiden ser sund ud."
            elif result["score"] >= 50:
                score_message = "Et fint udgangspunkt, men der er plads til forbedringer."
            else:
                score_message = "Der er flere SEO-områder, som bør forbedres."

            content = f"""
            <div class="card">
                <div class="badge">✦ ANALYSE GENNEMFØRT</div>

                <h1>
                    Dit website er
                    <span class="gradient-text">scannet.</span>
                </h1>

                <p class="description">
                    Her er resultatet af den tekniske SEO-analyse.
                </p>

                <div class="score-section">
                    <div class="score-circle">
                        <div class="score-number">
                            {result["score"]}
                            <small>ud af 100</small>
                        </div>
                    </div>

                    <div>
                        <h2>SEO-score</h2>
                        <p class="description">
                            {score_message}
                        </p>
                    </div>
                </div>

                <div class="result-grid">
                    <div class="result-item full-width">
                        <div class="result-label">Analyseret hjemmeside</div>
                        <div class="result-value">{safe_url}</div>
                    </div>

                    <div class="result-item">
                        <div class="result-label">HTTP-status</div>
                        <div class="result-value good">
                            ● {result["status_code"]}
                        </div>
                    </div>

                    <div class="result-item">
                        <div class="result-label">HTTPS-forbindelse</div>
                        <div class="result-value {https_class}">
                            {https_text}
                        </div>
                    </div>

                    <div class="result-item full-width">
                        <div class="result-label">
                            Sidetitel · {result["title_length"]} tegn
                        </div>
                        <div class="result-value {title_class}">
                            {safe_title}
                        </div>
                    </div>

                    <div class="result-item full-width">
                        <div class="result-label">
                            Første H1 · {result["h1_count"]} H1-tags fundet
                        </div>
                        <div class="result-value {h1_class}">
                            {safe_h1}
                        </div>
                    </div>

                    <div class="result-item full-width">
                        <div class="result-label">
                            Metabeskrivelse · {result["meta_length"]} tegn
                        </div>
                        <div class="result-value {meta_class}">
                            {safe_meta}
                        </div>
                    </div>

                    <div class="result-item">
                        <div class="result-label">Billeder</div>
                        <div class="result-value">
                            {result["image_count"]} billeder
                        </div>
                    </div>

                    <div class="result-item">
                        <div class="result-label">Manglende alt-tekst</div>
                        <div class="result-value {alt_class}">
                            {result["missing_alt"]} billeder
                        </div>
                    </div>

                    <div class="result-item">
                        <div class="result-label">Links testet</div>
                        <div class="result-value">
                            {result["checked_links"]}
                        </div>
                    </div>

                    <div class="result-item">
                        <div class="result-label">Døde links</div>
                        <div class="result-value {link_class}">
                            {result["broken_links"]}
                        </div>
                    </div>

                    <div class="result-item full-width">
                        <div class="result-label">Canonical-adresse</div>
                        <div class="result-value">
                            {safe_canonical}
                        </div>
                    </div>
                </div>

                <a class="back-button" href="/">
                    ← Start en ny analyse
                </a>
            </div>
            """

            return page_template(content)

        except requests.exceptions.RequestException:
            content = """
            <div class="card">
                <div class="badge">⚠ ANALYSEN MISLYKKEDES</div>

                <h1>
                    Vi kunne ikke nå
                    <span class="gradient-text">hjemmesiden.</span>
                </h1>

                <p class="description">
                    Kontrollér adressen og prøv igen.
                    Du kan for eksempel skrive google.dk.
                </p>

                <a class="back-button" href="/">
                    ← Prøv igen
                </a>
            </div>
            """

            return page_template(content)

    content = """
    <div class="card">
        <div class="badge">✦ JULIUS SEO SCAN ENGINE</div>

        <h1>
            Find fejl før
            <span class="gradient-text">Google gør.</span>
        </h1>

        <p class="description">
            Indtast en hjemmeside og få en rigtig teknisk SEO-analyse
            med score, titel, H1, billeder, links og metabeskrivelse.
        </p>

        <form method="POST" class="form-box">
            <input
                type="text"
                name="website"
                placeholder="Skriv for eksempel nike.com"
                required
                autocomplete="off"
            >

            <button type="submit">
                Start magisk analyse ✦
            </button>
        </form>

        <div class="features">
            <div class="feature">
                <div class="feature-icon">⚡</div>
                <strong>Hurtig scanning</strong>
                <span>
                    Siden analyseres automatisk på få sekunder.
                </span>
            </div>

            <div class="feature">
                <div class="feature-icon">🔍</div>
                <strong>Rigtig SEO-kontrol</strong>
                <span>
                    Tjekker titel, H1, metadata, billeder og links.
                </span>
            </div>

            <div class="feature">
                <div class="feature-icon">🏆</div>
                <strong>SEO-score</strong>
                <span>
                    Hjemmesiden får en samlet score ud af 100.
                </span>
            </div>
        </div>
    </div>
    """

    return page_template(content)


if __name__ == "__main__":
    app.run(debug=True)