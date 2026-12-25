"""Keep search metadata and the sitemap correct on every page.

For each page at the repo root this adds whatever is missing (canonical, Open Graph,
Twitter card, icon) and structured data (JSON-LD), inside the seo:start / seo:end markers.
Tags already written by hand stay as they are. Running it twice changes nothing.
It also rewrites sitemap.xml from the pages that exist, dated by their last human edit.
"""
import datetime, html, json, pathlib, re, subprocess, sys
from html.parser import HTMLParser

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import seo_titles  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://ditoman.com/"
START, END = "<!-- seo:start -->", "<!-- seo:end -->"
# Google Analytics 4, property ditoman.com (account Ditoman), added 2 Dec 2026. Loads async, never blocks the page.
GA_ID = "G-WD13ZZBQL6"
SKIP = {"404.html"}
ARTICLES = {"book-the-omnivores-dilemma.html", "book-learning-from-las-vegas.html", "book-water-is-for-fighting-over.html", "book-easy-money.html", "book-number-go-up.html", "book-prophecy.html", "book-a-city-on-mars.html", "book-soft-city.html", "book-the-art-of-spending-money.html", "book-the-worlds-i-see.html", "book-spillover.html", "book-structures.html", "book-the-power-law.html", "book-fintech-wars.html", "book-empty-planet.html", "book-superbloom.html", "book-slow-productivity.html", "book-the-protestant-ethic-and-the-spirit-of-capitalism.html", "book-the-carbon-crunch.html", "book-naked-economics.html", "book-irrational-exuberance.html", "book-the-infinity-machine.html", "book-uncommon-grounds.html", "book-a-pattern-language.html", "book-the-art-and-architecture-of-islam-1250-1800.html", "book-the-house-of-wisdom.html", "book-the-silk-roads.html", "book-the-elusive-quest-for-growth.html", "book-the-geography-of-nowhere.html", "book-the-well-tempered-city.html", "book-bottled-lightning.html", "book-eve.html", "book-ends-of-the-earth.html", "book-science-and-islam.html", "book-dead-aid.html", "book-dead-in-the-water.html", "book-hacking-growth.html", "book-the-start-up-of-you.html", "book-the-almanack-of-naval-ravikant.html", "book-working-backwards.html", "book-brazillionaires.html", "book-tropical-gangsters.html", "book-hit-refresh.html", "book-the-lean-product-playbook.html", "book-start-with-why.html", "book-inspired.html", "book-the-singularity-is-nearer.html", "book-the-commanding-heights.html", "book-winning-in-emerging-markets.html", "book-john-of-john.html", "book-the-things-we-never-say.html", "book-generation-maybe.html", "book-alexander.html", "book-start-up-nation.html", "book-genius-makers.html", "book-rebooting-ai.html", "book-prompt-engineering-for-generative-ai.html", "book-ai-2041.html", "book-artificial-intelligence.html", "book-machine-platform-crowd.html", "book-the-business-of-platforms.html", "book-platform-revolution.html", "book-zero-marginal-cost-society.html", "book-automate-the-boring-stuff-with-python.html", "book-lean-analytics.html", "book-hands-on-large-language-models.html", "book-competing-in-the-age-of-ai.html", "book-designing-machine-learning-systems.html", "book-the-age-of-ai.html", "book-life-3-0.html", "book-human-machine.html", "book-power-and-prediction.html", "book-the-next-billion-users.html", "book-the-billionaire-raj.html", "book-the-hardware-hacker.html", "book-alibaba.html", "book-the-other-path.html", "book-creating-a-world-without-poverty.html", "book-jugaad-innovation.html", "book-frugal-innovation.html", "book-rework.html", "book-company-of-one.html", "book-the-100-startup.html", "book-originals.html", "book-range.html", "book-the-anxious-generation.html", "book-gen-z-work.html", "book-igen.html", "book-generations.html", "book-hooked.html", "book-venture-deals.html", "book-the-founders-dilemmas.html", "book-founders-at-work.html", "book-running-lean.html", "book-crossing-the-chasm.html", "book-blitzscaling.html", "book-traction.html", "book-the-mom-test.html", "book-the-good-life.html", "book-outlive.html", "book-super-agers.html", "book-the-blue-zones.html", "book-being-mortal.html", "book-exercised.html", "book-losing-the-signal.html", "book-transforming-nokia.html", "book-reentry.html", "book-the-one-device.html", "book-the-idea-factory.html", "book-tubes.html", "book-the-master-switch.html", "book-satellite-communications.html", "book-fundamentals-of-wireless-communication.html", "book-5g-nr.html", "book-why-we-sleep.html", "book-a-culture-of-growth.html", "book-mindset.html", "book-enlightenment-now.html", "book-lost-enlightenment.html", "book-the-startup-owners-manual.html", "book-the-hard-thing-about-hard-things.html", "book-the-family-firm.html", "book-daring-greatly.html", "book-becoming.html", "book-hidden-figures.html", "book-chinas-economy.html", "book-india-unbound.html", "book-the-elephant-and-the-dragon.html", "book-i-am-malala.html", "book-educated.html", "book-half-the-sky.html", "book-the-opposite-of-spoiled.html", "book-cribsheet.html", "book-expecting-better.html", "book-fair-play.html", "book-the-price-of-motherhood.html", "book-a-treatise-on-the-family.html", "book-a-room-of-ones-own.html", "book-the-confidence-code.html", "book-drop-the-ball.html", "book-the-feminine-mystique.html", "book-who-cooked-adam-smiths-dinner.html", "book-if-women-counted.html", "book-women-dont-ask.html", "book-unfinished-business.html", "book-the-second-shift.html", "book-career-and-family.html", "book-lean-in.html", "book-invisible-women.html", "book-the-indian-ocean-in-world-history.html", "book-the-persian-gulf-in-history.html", "book-built.html", "book-filterworld.html", "book-the-power-of-creative-destruction.html", "book-the-world-without-us.html", "book-the-price-of-inequality.html", "book-portfolios-of-the-poor.html", "book-scarcity.html", "book-clean-architecture.html", "book-fault-lines.html", "book-atomic-awakening.html", "book-our-renewable-future.html", "book-the-war-below.html", "book-energy-transitions.html", "book-hands-on-machine-learning-with-scikit-learn-keras-and-tensorflow.html", "book-climate-capitalism.html", "book-the-price-is-wrong.html", "book-refactoring.html", "book-the-star-builders.html", "book-the-little-book-of-common-sense-investing.html", "book-same-as-ever.html", "book-good-economics-for-hard-times.html", "book-a-life-on-our-planet.html", "book-clean-disruption-of-energy-and-transportation.html", "book-the-powerhouse.html", "book-build.html", "book-drawdown.html", "book-a-bright-future.html", "book-the-great-escape.html", "book-existentialism-is-a-humanism.html", "book-discourse-on-the-method.html", "book-the-enchiridion.html", "book-the-big-fix.html", "book-the-prize.html", "book-the-scout-mindset.html", "book-dont-make-me-think.html", "book-build-a-large-language-model-from-scratch.html", "book-the-culture-map.html", "book-electrify.html", "book-the-grid.html", "book-water-4-0.html", "book-water-always-wins.html", "book-the-water-paradox.html", "book-water-a-biography.html", "ai-neuralese-human-oversight.html", "farre-iran-2026-technology-industry.html", "defence-security-resilience-bank-dsrb.html", "rent-the-sun.html", "bank-cyber-attacks.html", "paraguay-ueno.html", "quantum-race.html", "ai-cyber-disaster.html", "russia-crypto-retail.html", "negative-electricity-prices.html", "deepfake-ceo.html", "who-owns-the-news.html", "book-money.html", "book-read-write-own.html", "book-speed-scale.html", "book-python-crash-course.html", "book-sustainable-energy-without-the-hot-air.html", "book-clean-code.html", "book-the-world-for-sale.html", "book-how-music-got-free.html", "book-mission-economy.html", "book-the-rare-metals-war.html", "book-the-pragmatic-programmer.html", "book-energy-and-civilization.html", "bitcoin-50k-trust-or-new-era.html", "xdrive-personalized-cancer-treatment.html", "fertility-clock-eggs-ivf-family-economy.html", "book-napoleons-buttons.html", "book-crude-volatility.html", "book-taming-the-sun.html", "book-the-bottom-billion.html", "book-ai-engineering.html", "book-cadillac-desert.html", "eco-summit-tehran-regional-trade.html", "information-overload-uncertainty-tolerance.html", "medicine-beyond-earth-iss-research.html", "satoshi-era-bitcoin-awakens.html", "book-code.html", "book-superforecasting.html", "book-not-the-end-of-the-world.html", "book-the-big-thirst.html", "book-the-elements-of-power.html", "book-naked-statistics.html", "world-crosses-2c-iran-water.html", "book-shoe-dog.html", "book-the-song-machine.html", "book-grokking-algorithms.html", "iran-crypto-sanctions-pressure.html", "book-volt-rush.html", "book-computer-networking.html", "book-the-quest.html", "bitcoin-quantum-computing-threat.html", "sharif-heatbox-gas-stations.html", "book-the-art-of-statistics.html", "book-how-not-to-be-wrong.html", "book-the-data-detective.html", "book-the-12-million-stuffed-shark.html", "book-the-creative-act.html", "book-the-signal-and-the-noise.html", "fusion-l-h-transition-solved.html", "universities-in-the-age-of-ai.html", "water-from-desert-air-iran.html", "book-trillions.html", "book-the-rise-of-the-creative-class.html", "book-weapons-of-math-destruction.html", "book-material-world.html", "book-cobalt-red.html", "book-mine.html", "calculating-empires-technology-power.html", "book-the-age-of-surveillance-capitalism.html", "book-atlas-of-ai.html", "warren-buffett-value-of-patience.html", "book-virtual-competition.html", "book-rules-for-a-flat-world.html", "book-the-black-box-society.html", "book-tomorrow-s-lawyers.html", "book-blockchain-and-the-law.html", "book-the-brussels-effect.html", "book-radical-markets.html", "book-the-curse-of-bigness.html", "book-the-code-of-capital.html", "saxo-outrageous-predictions-2027.html", "ford-cologne-end-of-car-production.html", "book-freakonomics.html", "book-the-great-hanoi-rat-hunt.html", "book-der-kobra-effekt.html", "south-korea-trillion-dollar-exports.html", "japan-economy-2027-outlook.html", "ai-drug-design-tencent-nature.html", "iran-natural-white-hydrogen-fuel-of-the-future.html", "uk-housing-affordability-25-year-low.html", "forbes-30-under-30-hall-of-shame.html", "spain-election-2026-economy-immigration-iran.html", "cobra-effect-when-solutions-become-the-problem.html", "china-factory-slowdown-iran-prices.html", "tesla-emag-german-engineering-robots.html", "internet-down-digital-resilience.html", "book-the-fourth-industrial-revolution.html", "book-blockchain-revolution.html", "book-the-ai-book.html", "book-the-entrepreneurial-state.html", "book-macroeconomics-a-european-perspective.html", "book-the-concepts-and-practice-of-mathematical-finance.html", "book-capitalism-and-freedom.html", "book-open-veins-of-latin-america.html", "book-the-great-demographic-reversal.html", "book-from-third-world-to-first.html", "book-defi-and-the-future-of-finance.html", "book-principles-for-dealing-with-the-changing-world-order.html", "book-the-great-leveler.html", "book-the-lean-startup.html", "book-the-third-pillar.html", "book-chip-war.html", "book-microeconomics.html", "book-globalization-and-its-discontents.html", "book-the-cryptopians.html", "book-the-chinese-economy-adaptation-and-growth.html", "book-cryptoassets.html", "book-the-toyota-way.html", "book-small-is-beautiful.html", "book-the-regtech-book.html", "book-the-third-revolution.html", "book-antifragile.html", "book-kicking-away-the-ladder.html", "book-competitive-advantage.html", "book-macroeconomics.html", "book-the-world-is-flat.html", "book-options-futures-and-other-derivatives.html", "book-frontiers-of-digital-finance.html", "book-the-globalization-paradox.html", "book-the-box.html", "book-the-black-swan.html", "book-how-the-world-really-works.html", "book-investments.html", "book-international-economics-theory-and-policy.html", "book-the-innovators-dilemma.html", "book-power-and-progress.html", "sand-battery-finland-iran.html", "book-the-economy.html", "book-zero-to-one.html", "book-the-future-of-money.html", "book-the-end-of-banking.html", "book-rise-of-the-robots.html", "book-the-cashless-revolution.html", "book-intermediate-microeconomics.html", "book-the-mystery-of-capital.html", "book-capital-in-the-twenty-first-century.html", "book-blockchain-crypto-assets-and-financial-innovation.html", "book-the-fintech-book.html", "book-the-travels-of-a-t-shirt-in-the-global-economy.html", "book-the-moral-economy.html", "book-misbehaving.html", "law-freedom-or-control.html", "book-the-price-of-time.html", "book-the-value-of-everything.html", "book-economics-the-users-guide.html", "book-investment-valuation.html", "book-the-great-transformation.html", "book-principles-of-economics.html", "book-ai-superpowers.html", "book-the-coming-wave.html", "book-the-future-is-asian.html", "book-nudge.html", "book-the-singapore-story.html", "book-development-as-freedom.html", "book-the-future-of-money-investments-and-financial-services.html", "book-advanced-macroeconomics.html", "book-mastering-ethereum.html", "book-the-road-to-serfdom.html", "book-poor-economics.html", "book-how-asia-works.html", "uk-pensions-iran-social-security.html", "book-a-random-walk-down-wall-street.html", "book-against-the-gods.html", "book-the-great-convergence.html", "book-mastering-bitcoin.html", "book-the-undercover-economist.html", "book-the-bitcoin-standard.html", "book-a-theory-of-justice.html", "book-the-paytech-book.html", "book-the-wealth-and-poverty-of-nations.html", "book-blue-ocean-strategy.html", "book-prediction-machines.html", "book-the-narrow-corridor.html", "book-the-internet-of-money.html", "book-economics.html", "book-bank-4-0.html", "book-the-ascent-of-money.html", "book-doughnut-economics.html", "book-the-end-of-poverty.html", "book-the-new-map.html", "book-the-second-machine-age.html", "france-recession-2026-europe.html", "book-the-intelligent-investor.html", "book-what-money-cant-buy.html", "book-the-economics-of-artificial-intelligence-an-agenda.html", "book-the-story-of-art.html", "book-thinking-strategically.html", "book-how-to-lie-with-statistics.html", "book-digital-minimalism.html", "book-co-intelligence.html", "book-factfulness.html", "book-thinking-in-systems.html", "book-why-nations-fail.html", "book-the-psychology-of-money.html", "book-thinking-fast-and-slow.html", "europe-birth-rate-iran-young-population.html", "learn-to-think-10-skills-10-books.html", "global-electricity-demand-2050-iran.html", "book-the-east-asian-miracle.html", "book-cryptocurrency-all-in-one-for-dummies.html", "us-europe-lessons-iran-prosperity.html", "discipline-first-condition-of-progress.html", "china-iran-rail-trade-routes.html", "digital-euro-europe-payments-iran.html", "arash-ferdowsi-dropbox-cloud-storage.html", "brain-computer-interface-mental-privacy.html", "never-colonized-countries-iran.html", "world-depends-on-countries-iran.html", "world-in-five-frames-2025.html", "eu-50-billion-sovereign-tech-fund.html", "us-bitcoin-reserve-20-year-bill.html", "doto-dotone-zanjani-crypto.html", "remote-income-from-iran.html", "ai-jobs-wrong-question.html", "us-treasury-fincen-cyber-incident.html", "bitcoin-weekly-outlook-fear-zone.html", "weight-loss-drugs-economy-glp1.html", "turkey-digital-dollar-circle-paribu.html", "arak-biodegradable-bone-implant.html", "el-nino-2027-hottest-year.html", "carbon-exporters-2026.html", "digital-cheque-iran-2026.html", "iran-electricity-century.html", "artex-ai-cyberattacks-2026.html", "turkey-energy-hub-2026.html", "book-stop-letting-everything-affect-you.html", "china-global-investment-2026.html", "iran-online-media-2026.html", "crypto-selloff-nov-2026.html", "book-absent-superpower.html", "books.html", "iran-population-map.html", "ai-yang-mills.html", "geothermal-energy.html", "desert-farming.html", "ai-infrastructure.html", "silver-drivers.html", "trilateral-summit.html", "gold-3d-printing.html", "china-hightech-october.html", "battery-water-glue.html", "microsoft-outage.html", "smart-announcements.html", "crypto-crash.html", "ai-small-business.html", "project-faro.html", "ai-tickets.html", "europe-welfare.html", "not-your-fault.html", "ai-integrators.html", "carbon-bends.html", "toys-kidults.html", "oldest-cities.html", "kids-ai-money.html", "household-economy.html", "iran-trees.html", "news-readers.html", "iran-vehicles.html", "fateh-reactor.html", "iran-built.html", "cinnagen.html", "iran-zinc.html", "morvarid-eo.html", "hangang.html", "staying-in.html", "pistachio-ai.html", "sina-surgical-robot.html", "creative-destruction-schumpeter-economic-progress.html", "iran-solar-528mw-dec-2026.html"}
ARTICLES.add("hormuz-oil-household-economy.html")
ARTICLES.add("gulf-shared-economic-security.html")
ARTICLES.add("rare-earth-free-motor-ornl-borgwarner.html")
ARTICLES.add("shaparak-iran-card-payments-aban-1405.html")
ARTICLES.add("europe-political-gaps-euro-dollar-gold-2027.html")
ARTICLES.add("real-profit-toman-dollar-gold.html")
ARTICLES.add("laser-grid-vegetation-iran.html")
ARTICLES.add("dubai-abu-dhabi-capital-security-mirage.html")
ARTICLES.add("digital-euro-deal-december-2026.html")
ARTICLES.add("cost-of-non-expert-decisions.html")
ARTICLES.add("urban-night-economy-interactive-lighting.html")
ARTICLES.add("philosophy-art-of-living-stoicism-descartes-existentialism.html")
ARTICLES.add("rolls-royce-zeekr-ultra-luxury-redefined.html")
ARTICLES.add("nasdaq-2026-gains-erased.html")
ARTICLES.add("blockchain-projects-real-growth-2026.html")
ARTICLES.add("davos-2027-hormuz-iran.html")
ARTICLES.add("iran-rare-earths-world-demand.html")
ARTICLES.add("china-europe-trade-iran-production.html")
ARTICLES.add("daniela-amodei-claude-women-entrepreneurship.html")


def classic_cards():
    """Pages with a card in the stories section of the classic homepage (book summaries among them). They keep the
    structured data they had; the news list itself is homepage_stories()."""
    for name in ("classic.html", "index.html"):
        f = ROOT / name
        if not f.exists():
            continue
        src = f.read_text(encoding="utf-8")
        if 'id="stories"' not in src:
            continue
        sec = src[src.index('id="stories"'):]
        sec = sec[:sec.index("</section>")] if "</section>" in sec else sec
        return {h for h in re.findall(r'<a class="co-card[^"]*"[^>]*href="([^"#?/:]+\.html)"', sec) if (ROOT / h).exists()}
    return set()


def homepage_stories():
    """The reports and news of the site: the pages search lists as "story" (a card on the classic homepage) or
    "report" (no card, but a report by its own badge), by the same rule (build_search.classify). Every one is a
    NewsArticle with datePublished from git (first_time) and goes into news-sitemap.xml and both RSS feeds, so a new
    report needs no hand-made list (11 Dec 2026: six reports were missing; 18 Dec 2026: 19 reports without a card were
    WebPage). Lessons, books, companies, market and Iran pages are not in it."""
    from build_search import news_pages
    return {h for h in news_pages() if (ROOT / h).exists()}


STORIES = homepage_stories()
ARTICLES |= STORIES | classic_cards()

# Pages whose content comes from data files that robots update.
DATA_SOURCES = {"posts.html": ["telegram/feed.json"], "prices.html": ["market"], "calendar.html": ["calendar"]}
# one page per price (scripts/build_price_pages.py): dated by the price data, rewritten twice a day
DATA_SOURCES.update({p.name: ["market/series"] for p in ROOT.glob("*-price*.html")})
PDFS = ["whitepaper-v5.pdf", "whitepaper-v5-fa.pdf"]

ORG = {
    # a news media organisation (schema.org subtype of Organization): Google reads publishingPrinciples and the
    # contact page as signs of who stands behind the reporting (11 Dec 2026)
    "@type": "NewsMediaOrganization",
    "@id": BASE + "#organization",
    "name": "Ditoman",
    "alternateName": ["دیتومان", "DiToman", "Ditoman TMN"],
    "url": BASE,
    "logo": {"@type": "ImageObject", "url": BASE + "icon-512.png", "width": 512, "height": 512},
    "foundingDate": "2022",
    "description": "Ditoman documents Iran's industry and technology with market data, fact checks and free finance and crypto lessons, in Persian and English.",
    "sameAs": ["https://www.instagram.com/ditoman.media/", "https://t.me/Ditoman_tm", "https://ble.ir/Ditoman", "https://eitaa.com/DiToman", "https://rubika.ir/DiToman"],
    "publishingPrinciples": BASE + "editorial.html",
    "correctionsPolicy": BASE + "editorial.html",
    "contactPoint": {"@type": "ContactPoint", "contactType": "editorial", "url": BASE + "contact.html",
                     "availableLanguage": ["fa", "en"]},
}
SITE = {
    "@type": "WebSite",
    "@id": BASE + "#website",
    "name": "Ditoman",
    "alternateName": ["دیتومان", "DiToman"],
    "url": BASE,
    "description": "Iran is building. We document it: industry and technology stories, price history, fact checks and free finance and crypto lessons.",
    "inLanguage": ["fa", "en", "ar", "tr", "ru", "zh", "pt", "es", "fr", "de"],
    "publisher": {"@id": BASE + "#organization"},
}


def git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""


def first_date(path):
    out = git("log", "--diff-filter=A", "--format=%cs", "--", path)
    return out.splitlines()[-1] if out else ""


def _full_history():
    """A shallow clone sees every page as 'added' at its oldest commit, which stamped 2026-12-07 as the publication date of
    ~1000 pages (9 Dec 2026). Deepen the history first; if that is impossible, stop instead of writing wrong dates."""
    if git("rev-parse", "--is-shallow-repository") == "true":
        git("fetch", "--unshallow", "--quiet")
        if git("rev-parse", "--is-shallow-repository") == "true":
            raise SystemExit("build_seo: shallow git clone - refusing to compute publication dates. Run: git fetch --unshallow")


_ADDED = None


def first_time(path):
    """The exact time a page first reached main (ISO 8601, UTC): the publication time of an article
    (4 Dec 2026: datePublished and the news sitemap carried only the day)."""
    global _ADDED
    if _ADDED is None:
        _full_history()
        _ADDED = {}
        out = git("log", "--diff-filter=A", "--name-only", "--format=@%cI", "--", "*.html")
        when = ""
        for line in out.splitlines():
            if line.startswith("@"):
                when = line[1:]
            elif line.strip():
                _ADDED[line.strip()] = when   # newest first, so the first add wins
    ts = _ADDED.get(path, "")
    if not ts:
        return ""
    return datetime.datetime.fromisoformat(ts).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


_EDITS = None


def _edit_map():
    """file -> date of its last content edit: commits by people (not ditoman-bot) that touched fewer than 80 files.
    Site-wide restyles and rebuilds change hundreds of pages at once without changing what they say, so they do not
    count as an edit of each page (3 Dec 2026: lastmod and dateModified had become "today" for every page)."""
    global _EDITS
    if _EDITS is None:
        _full_history()
        _EDITS = {}
        out = git("log", "--format=@@%cs|%an", "--name-only", "--no-renames")
        for chunk in out.split("@@")[1:]:
            lines = [x for x in chunk.splitlines() if x.strip()]
            if not lines:
                continue
            date, author = lines[0].split("|", 1)
            files = lines[1:]
            if author == "ditoman-bot" or len(files) >= 80:
                continue
            for f in files:
                _EDITS.setdefault(f, date)   # git log runs newest first
        try:
            for f, d in json.loads((ROOT / "data" / "content-edits.json").read_text(encoding="utf-8")).items():
                if not f.startswith("_") and d > _EDITS.get(f, ""):
                    _EDITS[f] = d
        except (FileNotFoundError, ValueError):
            pass
    return _EDITS


def human_date(*paths):
    """Last content edit by a person (see _edit_map); if a page has none, its first commit."""
    m = _edit_map()
    dates = [m[p] for p in paths if p in m]
    if dates:
        return max(dates)
    return max([first_date(p) for p in paths] or [""])


def _old_human_date(*paths):
    """Last edit by a person, ignoring the robot's own commits."""
    # SEO-only commits (titles, schema, image attributes) are not content edits either
    return git("log", "-1", "--format=%cs", "--perl-regexp", "--author=^(?!ditoman-bot)",
               "--invert-grep", "--grep=^SEO", "--", *paths)


def any_date(*paths):
    return git("log", "-1", "--format=%cs", "--", *paths)


def find(pattern, text):
    m = re.search(pattern, text, re.I | re.S)
    return html.unescape(m.group(1)).strip() if m else ""


def clean(title):
    pat = r"\s*\|\s*(Ditoman Learn|Ditoman|Iranian Companies|آموزش دیتومان|دیتومان|شرکت‌های ایرانی)\s*$"
    prev = None
    while prev != title:
        prev, title = title, re.sub(pat, "", title).strip()
    return title


def crumbs(*items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u}
            for i, (n, u) in enumerate(items)
        ],
    }


# share picture overrides (a wide 1200x630 picture where the page leads with a 16:9 illustration instead of a square cover)
OG_OVERRIDE = {"iran-free-zone-car-imports-1405.html": "editorial/iran-free-zone-car-imports-1405/og.jpg", "mammoth-carbon-removal-2026.html": "editorial/mammoth-carbon-removal-2026/og.jpg", "real-profit-toman-dollar-gold.html": "editorial/real-profit-toman-dollar-gold/og.jpg", "shaparak-iran-card-payments-aban-1405.html": "editorial/shaparak-iran-card-payments-aban-1405/og.jpg", "europe-political-gaps-euro-dollar-gold-2027.html": "editorial/europe-political-gaps-euro-dollar-gold-2027/og.jpg", "laser-grid-vegetation-iran.html": "editorial/laser-grid-vegetation-iran/og.jpg", "dubai-abu-dhabi-capital-security-mirage.html": "editorial/dubai-abu-dhabi-capital-security-mirage/og.jpg", "digital-euro-deal-december-2026.html": "editorial/digital-euro-deal-december-2026/og.jpg", "cost-of-non-expert-decisions.html": "editorial/cost-of-non-expert-decisions/og.jpg", "urban-night-economy-interactive-lighting.html": "editorial/urban-night-economy-interactive-lighting/og.jpg", "rare-earth-free-motor-ornl-borgwarner.html": "editorial/rare-earth-free-motor-ornl-borgwarner/og.jpg", "philosophy-art-of-living-stoicism-descartes-existentialism.html": "editorial/philosophy-art-of-living-stoicism-descartes-existentialism/og.jpg", "rolls-royce-zeekr-ultra-luxury-redefined.html": "editorial/rolls-royce-zeekr-ultra-luxury-redefined/og.jpg", "gulf-shared-economic-security.html": "editorial/gulf-shared-economic-security/og.jpg", "starlink-dual-use-connectivity.html": "editorial/starlink-dual-use-connectivity/og.jpg", "ai-neuralese-human-oversight.html": "editorial/ai-neuralese-human-oversight/og.jpg", "farre-iran-2026-technology-industry.html": "editorial/farre-iran-2026-technology-industry/og.jpg"}


def hero_image(text):
    for src in re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', text):
        if "logo" not in src and not src.startswith(("http", "data:", "brand/")):   # brand/: header and footer logos (V4.0)
            return src
    return "og-site.jpg"


def image_size(path):
    """Width and height read from the file header (PNG, JPEG, WebP), so no image library is needed in the
    site workflow. None when the file is missing or not one of these (3 Dec 2026)."""
    import struct
    try:
        b = path.read_bytes()
    except OSError:
        return None
    try:
        if b[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", b[16:24])
        if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
            kind = b[12:16]
            if kind == b"VP8 ":
                w, h = struct.unpack("<HH", b[26:30])
                return w & 0x3FFF, h & 0x3FFF
            if kind == b"VP8L":
                v = int.from_bytes(b[21:25], "little")
                return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
            if kind == b"VP8X":
                return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1
        if b[:2] == b"\xff\xd8":
            i = 2
            while i < len(b) - 9:
                if b[i] != 0xFF:
                    i += 1
                    continue
                marker = b[i + 1]
                if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    h, w = struct.unpack(">HH", b[i + 5:i + 9])
                    return w, h
                if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                    i += 2
                    continue
                i += 2 + struct.unpack(">H", b[i + 2:i + 4])[0]
    except (struct.error, IndexError):
        return None
    return None


try:
    ART_SCHEMA = json.loads((ROOT / "data" / "art-culture" / "index.json").read_text(encoding="utf-8")).get("schema", {})
except (FileNotFoundError, ValueError):
    ART_SCHEMA = {}


def company_slugs():
    return {f.stem + ".html" for f in (ROOT / "data" / "companies").glob("*.json")}


def page_lang(name):
    m = re.search(r"\.(en|ar|tr|ru|zh|pt|es|fr|de)\.html$", name)
    return m.group(1) if m else "fa"


OG_LOCALE = {"fa": "fa_IR", "en": "en_US", "ar": "ar_AR", "zh": "zh_CN", "tr": "tr_TR", "ru": "ru_RU", "pt": "pt_PT", "es": "es_ES", "fr": "fr_FR", "de": "de_DE"}


LANGS_RE = r"\.(en|ar|tr|ru|zh|pt|es|fr|de)\.html$"


def base_of(name):
    return re.sub(LANGS_RE, ".html", name)


def book_catalog():
    try:
        books = json.loads((ROOT / "data" / "books" / "catalog.json").read_text(encoding="utf-8"))["books"]
    except (FileNotFoundError, ValueError, KeyError):
        return {}
    return {b["slug"] + ".html": b for b in books if b.get("slug")}


BOOKS = book_catalog()
try:   # topic tags of each article (scripts/build_tags.py)
    _V = {t["slug"]: t for t in json.loads((ROOT / "data" / "tags.json").read_text(encoding="utf-8"))["tags"]}
    TAG_LABELS = {k: [_V[s] for s in v if s in _V] for k, v in json.loads((ROOT / "data" / "tags-assigned.json").read_text(encoding="utf-8")).items()}
except (FileNotFoundError, ValueError, KeyError):
    TAG_LABELS = {}


def book_entity(b, lang):
    book = {"@type": "Book", "name": b.get("en") or b.get("fa"),
            "author": {"@type": "Person", "name": b.get("authors_en") or b.get("authors_fa")}}
    if lang == "fa" and b.get("fa"):
        book["alternateName"] = b["fa"]
    if b.get("year"):
        book["datePublished"] = str(b["year"])
    isbn = b.get("isbn")
    if isinstance(isbn, list) and isbn:
        book["isbn"] = isbn[0]
    elif isinstance(isbn, str) and isbn:
        book["isbn"] = isbn
    return book


def _desks():
    """report -> (desk name fa, desk name en, hub page), from search-index.json and build_front.desk_of."""
    try:
        import sys
        sys.path.insert(0, str(ROOT / "scripts"))
        from build_front import DESKS, desk_of
        entries = json.loads((ROOT / "search-index.json").read_text(encoding="utf-8"))
    except Exception:   # never stop the metadata build for a breadcrumb
        return {}
    out = {}
    for x in entries:
        if x.get("k") != "story" or not x.get("u"):
            continue
        try:
            d = DESKS[desk_of(x)]
        except Exception:
            continue
        out[x["u"]] = (d["fa"], d["en"], d["href"])
    return out


DESK_OF = _desks()


def AUTHOR(name):
    """The named editor of the page's desk (data/authors.json, scripts/build_authors.py), else the organisation."""
    try:
        import build_authors
        pid = build_authors.author_of(name)[0]
        return build_authors.person_ld(pid, page_lang(name))
    except Exception:
        return {"@id": BASE + "#organization"}


def graph_for(name, title, desc, image, text):
    url = BASE + ("" if name == "index.html" else name)
    home = ("Ditoman", "")
    short = clean(title)
    home_lang = re.fullmatch(r"index\.(en|ar|tr|ru|zh|pt|es|fr|de)\.html", name)
    if name == "index.html" or home_lang:
        page = {"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc,
                "inLanguage": home_lang.group(1) if home_lang else "fa",
                "isPartOf": {"@id": BASE + "#website"}, "about": {"@id": BASE + "#organization"}}
        return [ORG, SITE, page]
    base = base_of(name)
    is_lesson = re.fullmatch(r"lesson\d+\.html", base)
    if base == "books.html":
        items = [{"@type": "ListItem", "position": i + 1, "url": BASE + (slug if name == base else slug[:-5] + name[len(base) - 5:])}
                 for i, slug in enumerate(sorted(BOOKS, key=lambda k: BOOKS[k].get("n", 0)))
                 if (ROOT / slug).exists() and (name == base or (ROOT / (slug[:-5] + name[len(base) - 5:])).exists())]
        page = {"@type": "CollectionPage", "@id": url + "#page", "url": url, "name": title, "description": desc,
                "inLanguage": page_lang(name), "isPartOf": {"@id": BASE + "#website"}, "publisher": ORG,
                "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}}
        return [page, crumbs(home, (short, name))]
    if is_lesson or base in ARTICLES:
        short = re.sub(r"^(Ditoman Learn\s*\|\s*)?(Lesson \d+\s*\|\s*)?", "", short)
        kind = "Article" if is_lesson or base in BOOKS else "NewsArticle"   # reports and news; lessons and book summaries stay Article
        art = {"@type": kind, "@id": url + "#article", "mainEntityOfPage": url, "headline": short[:110],
               "description": desc, "image": BASE + image, "inLanguage": page_lang(name),
               "author": AUTHOR(name), "publisher": ORG}
        published = first_time(base) or first_time(name) or first_date(base) or first_date(name)
        if published:
            art["datePublished"] = published
            modified = human_date(name)
            # dateModified is always given; when the page has not changed since the day it was published it equals
            # datePublished (the day of a later edit is enough: edits are not timed to the minute)
            art["dateModified"] = modified if modified and modified > published[:10] else published
        kw = TAG_LABELS.get(base)
        if kw:   # the article's topic tags (build_tags.py), in Persian on Persian pages, English elsewhere
            art["keywords"] = ", ".join(t["fa"] if page_lang(name) == "fa" else t["en"] for t in kw)
        if base in BOOKS:
            art["about"] = book_entity(BOOKS[base], page_lang(name))
        desk = DESK_OF.get(base) if kind == "NewsArticle" else None
        if desk:   # Ditoman > Economy & Markets > the report: search results show the section, not only the site name
            lang = page_lang(name)
            hub = desk[2] if lang == "fa" else desk[2][:-5] + "." + lang + ".html"
            if not (ROOT / hub).exists():
                hub = desk[2]
            art["articleSection"] = desk[0] if lang == "fa" else desk[1]
        art["isAccessibleForFree"] = True
        trail = ([home, ("Learn", "learn.html"), (short, name)] if is_lesson
                 else [home, ("Books", "books.html"), (short, name)] if base in BOOKS
                 else [home, (art["articleSection"], hub), (short, name)] if desk else [home, (short, name)])
        return [art, crumbs(*trail)]
    page = {"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": page_lang(name),
            "isPartOf": {"@id": BASE + "#website"}, "publisher": ORG}
    if 'data-markets-atlas=""' in text:
        from build_markets_atlas import INDEX, atlas_title, markets_by_route, structured_market, url as atlas_url
        lang = page_lang(name)
        atlas = atlas_url(INDEX, lang)
        trail = [home, (atlas_title(lang), atlas)]
        if name == atlas:
            page["@type"] = "CollectionPage"
        else:
            market = markets_by_route()[base[:-5]]
            page["mainEntity"] = structured_market(market, lang, url)
            trail.append((short, name))
        return [page, crumbs(*trail)]
    art = ART_SCHEMA.get(base)
    if art or base.startswith("art-"):   # the art encyclopedia (5 Dec 2026): the record as the page's main entity
        section = {"artist-": ("Artists", "art-artists.html"), "artwork": ("Artworks", "art-works.html"), "museum-": ("Museums", "art-museums.html")}
        trail = [home, ("Arts and culture", "culture.html")]
        for k, v in section.items():
            if base.startswith(k):
                trail.append(v)
        if art:
            page["mainEntity"] = art
            page["@type"] = "ProfilePage" if base.startswith("artist-") else "WebPage"
        else:
            page["@type"] = "CollectionPage"
        return [page, crumbs(*trail, (short, name))]
    if name in company_slugs():
        firm = re.sub(r"\s*\(.*$", "", clean(seo_titles.own(title)))   # the page's own title, not its search title
        page["about"] = {"@type": "Organization", "name": firm}
        return [page, crumbs(home, ("Companies", "companies.html"), (short, name))]
    return [page, crumbs(home, (short, name))]


def lazy_first(text):
    """Put loading="lazy" first in every <img>: Chrome's preload scanner otherwise starts
    fetching the src before it reads the attribute (2 Dec 2026: homepage 4.3 MB -> 1.4 MB on mobile)."""
    def fix(m):
        tag = m.group(0)
        if 'loading="lazy"' not in tag or tag.startswith('<img loading="lazy"'):
            return tag
        return '<img loading="lazy" ' + tag[5:].replace(' loading="lazy"', "", 1).lstrip()
    parts = re.split(r"(<script\b.*?</script>)", text, flags=re.S)
    return "".join(x if x.startswith("<script") else re.sub(r"<img\s[^>]*>", fix, x) for x in parts)


DESC_MAX = 155   # Google cuts snippets near 155-160 characters; a longer description ends mid-word in results


def cap_description(text):
    """Shorten any too-long description (meta, og, twitter) at a word boundary (Dec 2026)."""
    def short(v):
        if len(v) <= DESC_MAX:
            return v
        cut = v[:DESC_MAX]
        if " " in cut[60:]:
            cut = cut[:cut.rfind(" ")]
        return cut.rstrip(" ،,.;:") + "…"
    for tag in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        text = re.sub(r'(<meta\s+' + re.escape(tag) + r'\s+content=")(.*?)(")', lambda mm: mm.group(1) + short(mm.group(2)) + mm.group(3), text, count=1, flags=re.S)
    return text


TITLE_MAX = 65   # Google shows about 60-65 characters of a title (18 Dec 2026)
TITLE_BRAND = (" | Ditoman Learn", " | آموزش دیتومان", " | Ditoman", " | دیتومان")


def cap_title(text, name):
    """Shorten a too-long <title> on a Persian or English page (the other editions are left as they are), without
    new words: first the brand at the end goes (it stays in og:site_name and the logo); then a book summary keeps
    only the book's name ("Book summary: X, ten lessons ..." -> "Book summary: X") and a company record keeps "Company Profile".
    Anything else stays as written; titles shortened by hand are in scripts/seo_titles.json."""
    if page_lang(name) not in ("fa", "en"):
        return text
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    if not m:
        return text
    t = html.unescape(m.group(1).strip())
    if len(t) <= TITLE_MAX:
        return text
    for b in TITLE_BRAND:
        if t.endswith(b):
            t = t[: -len(b)]
            break
    if len(t) > TITLE_MAX:
        bm = re.match(r"(Book summary: .+?), ten lessons\b", t)
        if bm:
            t = bm.group(1)
        t = re.sub(r": Company Profile, Facts and History$", ": Company Profile", t)   # company records with a long name
    return text[: m.start(1)] + html.escape(t, quote=False) + text[m.end(1):]


# structured data of the Persian pages in Persian (23 Dec 2026): the site's own words, not names of works or people
LD_FA = {
    ORG["description"]: "دیتومان صنعت و فناوری ایران را با داده‌ی بازار، راستی‌آزمایی و درس‌های رایگان پول و کریپتو مستند می‌کند، به فارسی و انگلیسی.",
    SITE["description"]: "ایران می‌سازد و ما مستند می‌کنیم: گزارش‌های صنعت و فناوری، تاریخچه‌ی قیمت‌ها، راستی‌آزمایی و درس‌های رایگان پول و کریپتو.",
}
CRUMB_FA = {"Ditoman": "دیتومان", "Learn": "آموزش", "Books": "کتابخانه", "Companies": "شرکت‌ها", "Arts and culture": "هنر، فرهنگ و میراث",
            "Artists": "هنرمندان", "Artworks": "آثار هنری", "Museums": "موزه‌ها"}


ART_FIELDS = ("dateCreated", "artMedium", "description", "address", "addressLocality", "jobTitle", "nationality")


def _art_words():
    """English -> Persian of the arts records (date, material, one-line description, place), from the records themselves."""
    words = {}

    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get("en"), str) and isinstance(x.get("fa"), str):
                words.setdefault(x["en"], x["fa"])
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    for f in [ROOT / "data" / "art-culture" / "taxonomy.json", *sorted(p for k in ("artists", "artworks", "museums") for p in (ROOT / "data" / k).glob("*.json"))]:
        if f.exists():
            walk(json.loads(f.read_text(encoding="utf-8")))
    return words


ART_WORDS = _art_words()


def persian_ld(x):
    """A copy of the structured data with the site's own English words in Persian (Persian pages only)."""
    if isinstance(x, list):
        return [persian_ld(v) for v in x]
    if not isinstance(x, dict):
        return x
    out = {k: persian_ld(v) for k, v in x.items()}
    for k in ART_FIELDS if str(x.get("@id", "")).endswith("#entity") or x.get("@type") == "PostalAddress" else ():
        if isinstance(out.get(k), str):
            out[k] = ART_WORDS.get(out[k], out[k])
        elif isinstance(out.get(k), list):
            out[k] = [ART_WORDS.get(v, v) if isinstance(v, str) else v for v in out[k]]
    if out.get("description") in LD_FA:
        out["description"] = LD_FA[out["description"]]
    if out.get("@type") == "ListItem" and out.get("name") in CRUMB_FA:
        out["name"] = CRUMB_FA[out["name"]]
    return out


def persian_bio(text):
    """The editors' pages: the profile text in the page's structured data (scripts/build_authors.py writes the English one)."""
    try:
        people = json.loads((ROOT / "data" / "authors.json").read_text(encoding="utf-8"))["people"].values()
    except (FileNotFoundError, ValueError, KeyError):
        return text
    for p in people:
        text = text.replace('"description": ' + json.dumps(p["bio_en"], ensure_ascii=False), '"description": ' + json.dumps(p["bio_fa"], ensure_ascii=False))
    return text


def process(path):
    name = path.name
    original = path.read_text(encoding="utf-8")
    text = seo_titles.apply(cap_title(cap_description(original), name), name)
    bare = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", text, flags=re.S)
    if "</head>" not in bare:
        return
    title = find(r"<title>(.*?)</title>", bare)
    desc = find(r'<meta\s+name="description"\s+content="(.*?)"', bare)
    url = BASE + ("" if name == "index.html" else name)
    is_article = base_of(name) in ARTICLES or re.fullmatch(r"lesson\d+\.html", base_of(name))
    existing_img = find(r'property="og:image"\s+content="(.*?)"', bare).replace(BASE, "")
    if existing_img.startswith("brand/"):   # a header logo picked up by mistake after the V4.0 header (fixed 4 Dec 2026, Issue #11)
        existing_img = ""
    if existing_img in ("og-image.jpg", "og-home.jpg"):   # the site-wide share picture is now the homepage view (manager, 4 Dec 2026)
        existing_img = ""
    image = OG_OVERRIDE.get(base_of(name)) or (hero_image(bare) if is_article else (existing_img or "og-site.jpg"))
    e = lambda s: html.escape(s, quote=True)

    tags = []
    def want(marker, tag):
        if marker not in bare:
            tags.append(tag)
    want('rel="canonical"', f'<link rel="canonical" href="{url}" />')
    want('rel="icon"', '<link rel="icon" href="favicon.ico" sizes="48x48" /><link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png" /><link rel="apple-touch-icon" href="apple-touch-icon.png" /><link rel="manifest" href="site.webmanifest" />')
    want('og:type', f'<meta property="og:type" content="{"article" if is_article else "website"}" />')
    # the page language for share previews; kept here because this block is rewritten on every build (4 Dec 2026)
    want('og:locale', f'<meta property="og:locale" content="{OG_LOCALE[page_lang(name)]}" />')
    want('og:site_name', '<meta property="og:site_name" content="Ditoman" />')
    want('og:title', f'<meta property="og:title" content="{e(title)}" />')
    want('og:description', f'<meta property="og:description" content="{e(desc)}" />')
    want('og:url', f'<meta property="og:url" content="{url}" />')
    want('og:image', f'<meta property="og:image" content="{BASE}{image}" />')
    dims = image_size(ROOT / image.split("?")[0])
    if dims:   # share previews draw at the right shape on the first share (Facebook, LinkedIn, WhatsApp)
        want('og:image:width', f'<meta property="og:image:width" content="{dims[0]}" />')
        want('og:image:height', f'<meta property="og:image:height" content="{dims[1]}" />')
    want('og:image:alt', f'<meta property="og:image:alt" content="{e(title)}" />')
    # indexable pages: search may show the large picture (Google Discover, image results); noindex pages
    # already carry their own robots tag and are left alone
    if page_lang(name) not in SITEMAP_LANGS and base_of(name) != "index.html":
        # the other eight editions keep only their homepage in search until they are expanded (10 Dec 2026, manager):
        # the pages stay online for readers who arrive on them, but search engines are asked not to index them.
        # Add the language to SITEMAP_LANGS to bring it back (this tag then returns to the normal one).
        bare = re.sub(r'<meta\s+name="robots"[^>]*>\s*', "", bare)
        tags.append('<meta name="robots" content="noindex, follow" />')
    else:
        want('name="robots"', '<meta name="robots" content="max-image-preview:large" />')
    want('twitter:card', '<meta name="twitter:card" content="summary_large_image" />')
    # X/Twitter reads og: tags too, but some clients (and validators) want their own (3 Dec 2026)
    want('twitter:title', f'<meta name="twitter:title" content="{e(title)}" />')
    want('twitter:description', f'<meta name="twitter:description" content="{e(desc)}" />')
    want('twitter:image', f'<meta name="twitter:image" content="{BASE}{image}" />')
    lang = page_lang(name)
    if lang in FEEDS and "application/rss+xml" not in bare:
        # feed readers, news apps and aggregators find the latest reports from any page (11 Dec 2026)
        tags.append(f'<link rel="alternate" type="application/rss+xml" title="{FEEDS[lang][1]}" href="{BASE}{FEEDS[lang][0]}" />')
    if lang == "fa" and 'fonts.css' in bare and 'IRANYekanXFaNum-Regular.woff2" as="font"' not in bare:
        # the body text font starts with the page instead of after fonts.css: less text jump on slow mobile networks
        tags.append('<link rel="preload" href="fonts/iranyekanx/IRANYekanXFaNum-Regular.woff2" as="font" type="font/woff2" crossorigin />')
    data = {"@context": "https://schema.org", "@graph": graph_for(name, title, desc, image, bare)}
    if lang == "fa":
        data = persian_ld(data)
        if name.startswith("author-"):
            bare = persian_bio(bare)
    payload = json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")
    tags.append(f'<script type="application/ld+json">\n{payload}\n</script>')
    if "googletagmanager.com/gtag/js" not in bare:
        tags.append(f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>')
        tags.append("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
                    f"gtag('js',new Date());gtag('config','{GA_ID}');</script>")
    block = START + "\n" + "\n".join(tags) + "\n" + END + "\n"
    new = lazy_first(bare).replace("</head>", block + "</head>", 1)
    # the old site-wide share pictures written into page heads by hand become the homepage view (manager, 4 Dec 2026)
    new = re.sub(r'(content="https://ditoman\.com/)og-(?:image|home)\.jpg"', r'\1og-site.jpg"', new)
    # search engines show the largest declared icon: the 192 px D (4 Dec 2026)
    if "icon-192.png" not in new and 'href="favicon-32.png" />' in new:
        new = new.replace('href="favicon-32.png" />', 'href="favicon-32.png" />\n<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png" />', 1)
    if new != original:
        path.write_text(new, encoding="utf-8")


# Languages offered to search engines in the sitemaps. The site's first market is Persian and English (Dec 2026):
# a young domain gets little crawl attention, so the other editions stay online (without hreflang, see i18n/hl.py),
# but are left out of sitemap.xml and news-sitemap.xml until they are expanded. Add a code here to list them again.
# Their homepages (index.<lang>.html) are indexable and are listed.
SITEMAP_LANGS = {"fa", "en"}


class _RobotsMeta(HTMLParser):
    """Recognize robots directives regardless of attribute order, quotes or capitalization."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.noindex = False

    def handle_starttag(self, tag, attrs):
        if tag != "meta":
            return
        attrs = dict(attrs)
        agent = (attrs.get("name") or "").strip().lower()
        if agent in {"robots", "googlebot"}:
            directives = re.split(r"[,\s]+", (attrs.get("content") or "").lower())
            if "noindex" in directives or "none" in directives:
                self.noindex = True


def has_noindex(text):
    # The directives live in the head; ignore examples in article bodies and script strings.
    head = re.search(r"<head\b[^>]*>(.*?)</head\s*>", text, re.I | re.S)
    parser = _RobotsMeta()
    parser.feed(head.group(1) if head else text)
    parser.close()
    return parser.noindex


def eligible_for_sitemap(path):
    return ((page_lang(path.name) in SITEMAP_LANGS or base_of(path.name) == "index.html")
            and not has_noindex(path.read_text(encoding="utf-8")))


def sitemap(pages):
    pages = [p for p in pages if eligible_for_sitemap(p)]
    today = datetime.date.today().isoformat()
    from build_markets_atlas import INDEX, SOURCE, markets_by_route
    atlas_files = {f"{slug}.html" for slug in (INDEX, *markets_by_route())} if SOURCE.is_file() else set()
    atlas_stamp = (any_date(str(SOURCE.relative_to(ROOT))) or today) if atlas_files else ""
    rows = []

    def add(rel, loc):
        if base_of(rel) in atlas_files:
            stamp = atlas_stamp
        else:
            sources = DATA_SOURCES.get(rel)
            stamp = max(filter(None, [human_date(rel), *(any_date(s) for s in sources or [])]), default=today)
        rows.append(f"  <url><loc>{loc}</loc><lastmod>{stamp}</lastmod></url>")
    for p in pages:
        add(p.name, BASE + ("" if p.name == "index.html" else p.name))
    for pdf in PDFS:
        if (ROOT / pdf).is_file():
            add(pdf, BASE + pdf)
    news_sitemap(pages)
    body = "\n".join(rows)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "\n</urlset>\n", encoding="utf-8")


def within_news_window(published, now):
    """Use a rolling 48-hour UTC window, not three calendar dates."""
    if not published:
        return False
    try:
        stamp = datetime.datetime.fromisoformat(published.replace("Z", "+00:00"))
    except ValueError:
        return False
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=datetime.timezone.utc)
    return now - datetime.timedelta(hours=48) <= stamp <= now


def news_sitemap(pages):
    """Google News sitemap: news articles (not books or lessons) first published in the last 48 hours."""
    now = datetime.datetime.now(datetime.timezone.utc)
    rows = []
    for p in pages:
        base = base_of(p.name)
        if base not in ARTICLES or base in BOOKS or base.startswith("book") or base == "books.html":
            continue
        published = first_time(base) or first_time(p.name) or first_date(base) or first_date(p.name)
        if not within_news_window(published, now):
            continue
        title = clean(seo_titles.own(find(r"<title>(.*?)</title>", p.read_text(encoding="utf-8"))))
        loc = BASE + p.name
        rows.append(f"  <url><loc>{loc}</loc><news:news><news:publication><news:name>Ditoman</news:name>"
                    f"<news:language>{page_lang(p.name)}</news:language></news:publication>"
                    f"<news:publication_date>{published}</news:publication_date>"
                    f"<news:title>{html.escape(title, quote=False)}</news:title></news:news></url>")
    (ROOT / "news-sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n'
        + "\n".join(rows) + ("\n" if rows else "") + "</urlset>\n", encoding="utf-8")


# RSS 2.0 feeds of the latest reports, one per language in the sitemaps (11 Dec 2026)
FEEDS = {"fa": ("feed.xml", "دیتومان — تازه‌ترین گزارش‌ها"), "en": ("feed.en.xml", "Ditoman — latest reports")}
FEED_SIZE = 50
FEED_BOOKS = 12   # newest book summaries added to each feed


def rss_date(iso):
    d = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00")) if "T" in iso else \
        datetime.datetime.fromisoformat(iso + "T00:00:00+00:00")
    return d.strftime("%a, %d %b %Y %H:%M:%S +0000")


def feeds():
    x = lambda v: html.escape(v or "", quote=False)
    # the twelve newest book summaries go in too, next to the latest reports (16 Dec 2026; scripts/books/common.recent)
    sys.path.insert(0, str(ROOT / "scripts" / "books"))
    import common as books_common
    new_books = {b["slug"] + ".html" for b in books_common.recent(FEED_BOOKS)}
    for lang, (fname, ftitle) in FEEDS.items():
        items, book_items = [], []
        for base in {a for a in ARTICLES if a not in BOOKS and not a.startswith("book") and a != "books.html"} | new_books:
            name = base if lang == "fa" else base[:-5] + "." + lang + ".html"
            path = ROOT / name
            if not path.exists():
                continue
            text = path.read_text(encoding="utf-8")
            if has_noindex(text):
                continue
            published = first_time(base) or first_time(name) or first_date(base) or first_date(name)
            if not published:
                continue
            title = clean(seo_titles.own(find(r"<title>(.*?)</title>", text)))
            desc = find(r'<meta\s+name="description"\s+content="(.*?)"', text)
            image = find(r'property="og:image"\s+content="(.*?)"', text)
            (book_items if base in new_books else items).append((published, name, title, desc, image))
        items.sort(reverse=True)
        items = sorted(items[:FEED_SIZE] + book_items, reverse=True)
        rows = []
        for published, name, title, desc, image in items:
            enc = ""
            if image.startswith(BASE):
                f = ROOT / image[len(BASE):]
                if f.is_file():
                    mime = "image/jpeg" if f.suffix in (".jpg", ".jpeg") else "image/png" if f.suffix == ".png" else "image/webp"
                    enc = f'<enclosure url="{x(image)}" length="{f.stat().st_size}" type="{mime}" />'
            desk = DESK_OF.get(base_of(name)) or (("خلاصه کتاب", "Book summary") if base_of(name) in new_books else None)
            cat = f"<category>{x(desk[0] if lang == 'fa' else desk[1])}</category>" if desk else ""
            rows.append(f"  <item><title>{x(html.unescape(title))}</title><link>{BASE}{name}</link>"
                        f"<guid isPermaLink=\"true\">{BASE}{name}</guid><pubDate>{rss_date(published)}</pubDate>"
                        f"<description>{x(html.unescape(desc))}</description>{cat}{enc}</item>")
        home = BASE if lang == "fa" else f"{BASE}index.{lang}.html"
        built = rss_date(items[0][0]) if items else rss_date(datetime.date.today().isoformat())
        (ROOT / fname).write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n'
            f"  <title>{x(ftitle)}</title>\n  <link>{home}</link>\n"
            f'  <atom:link href="{BASE}{fname}" rel="self" type="application/rss+xml" />\n'
            f"  <description>{x(ORG['description'])}</description>\n  <language>{lang}</language>\n"
            f"  <lastBuildDate>{built}</lastBuildDate>\n"
            f"  <image><url>{BASE}icon-512.png</url><title>{x(ftitle)}</title><link>{home}</link></image>\n"
            + "\n".join(rows) + ("\n" if rows else "") + "</channel>\n</rss>\n", encoding="utf-8")


def main():
    pages = sorted((p for p in ROOT.glob("*.html") if p.name not in SKIP),
                   key=lambda p: (p.name != "index.html", p.name))
    for p in pages:
        process(p)
    sitemap(pages)
    feeds()
    print(f"{len(pages)} pages")


if __name__ == "__main__":
    main()
