# Affiliate products for platform scans

The scan searches "<product> review" for these names and shows where review pages are published now.
Order of sources: **1) the user's own products** (links library `parasite-seo-links.csv`, their niche) → **2) the current top of the marketplaces** (ClickBank, Digistore24, BuyGoods, MaxWeb, Everflow networks — open the marketplace by gravity / popularity, take 20–50 names in the user's niche) → **3) this seed list** when nothing else is at hand. The list ages fast: refresh it from the marketplaces, never treat it as current.

These are widely promoted public offers, used only as search probes — not recommendations.

## Supplements / nutra (ClickBank, BuyGoods, Digistore24)
Mitolyn
Java Burn
ProDentim
Puravive
Sugar Defender
LeanBiome
Ikaria Lean Belly Juice
Liv Pure
Alpilean
Quietum Plus
Sight Care
Nerve Fresh
Fluxactive Complete
Prostadine
Red Boost
Gluco Trust
Metanail
Tonic Greens
Pineal Guardian
Joint Genesis
Arctic Blast
Aqua Sculpt
Nagano Tonic
Glucoberry
Kerassentials
ProstaVive
Spartamax
Yu Sleep
NeuroQuiet

## Mind / manifestation (ClickBank)
Billionaire Brain Wave
Genius Wave
Wealth DNA Code
Dentitox Pro

## Niches from Rumer's starter offers (№114, from 0.86.0)

Every niche of Rumer's starter base (`starter_offers`) is also a scan niche: its products show which platforms carry reviews, codes and comparisons **for that niche** — finance and coupon niches live on other platforms than nutra (code-sharing sites, trading forums, deal communities, app-review hubs). Scan each niche with its own words, not only "review": run `platformscan.py` once per suffix (`--suffix "referral code"`, `--suffix "discount code"`…) or pass ready lines with `--suffix ""`.

| Niche | Products to probe | Suffixes besides "review" |
|---|---|---|
| VPN & privacy | NordVPN, Surfshark, ExpressVPN, Proton VPN, CyberGhost | coupon, vs, deal |
| Web hosting & builders | Hostinger, Bluehost, SiteGround, Wix, Namecheap | coupon code, vs, renewal price |
| Marketing / business SaaS | Systeme.io, Semrush, GetResponse, ClickFunnels, Kajabi | free plan, vs, discount |
| AI tools | ElevenLabs, Synthesia, Jasper AI, HeyGen, Murf AI | pricing, vs, alternative |
| Online courses | Coursera Plus, Google Data Analytics Certificate, Udemy, Skillshare | worth it, vs |
| Language learning | Preply, italki, Babbel, Busuu | vs, price, worth it |
| Crypto exchanges | Bybit, OKX, Binance, KuCoin, Bitget | referral code, legit, fees, vs |
| Crypto wallets | Ledger Nano X, Ledger Nano S Plus, Trezor Model T | vs, safe, setup |
| Prop trading firms | FTMO, FundedNext, The5ers, FundingPips, Topstep | discount code, review, payout, vs |
| Antivirus & identity | Bitdefender, Norton 360, Aura, McAfee, Surfshark One | vs, coupon, worth it |
| Coupon & referral apps | Temu, Shein, AliExpress, Rakuten, Honey | coupon code, code for existing users, legit |
| Amazon physical products | <best-sellers of the user's category> | review after, vs, best for |
| Gold IRA & metals | Augusta Precious Metals, Goldco, Birch Gold Group, American Hartford Gold | complaints, fees, vs |
| Licensed casino & betting | 888casino, LeoVegas, bet365 | bonus code, withdrawal time, legit |
| Sleep & mattresses | Puffy Lux, Nectar, Purple, Emma | vs, review after |
| Travel | GetYourGuide, Viator, Klook | tickets, worth it, vs |
| Dogs: supplements, DNA, food | PetLab Co, YuMOVE, Zesty Paws, Embark, Wisdom Panel, Ollie, The Farmer's Dog | vs, reviews, cost |
| Water filters & RO | AquaTru, Waterdrop, Clearly Filtered, Brita | vs, review, filter cost |
| Hydrogen water | Echo Water, Drink HRW, Piurify | worth it, vs |
| Smart rings & trackers | RingConn, Oura Ring, Ultrahuman Ring AIR, Whoop | vs, discount code, without subscription |
| LED masks & red light | Omnilux, CurrentBody, QuasarMD, Mito Red Light | vs, worth it |
| Titanium kitchenware | Taima, Titan Haus, Katori | vs, dull knives, legit |
| Barefoot shoes | Xero Shoes, Vivobarefoot, Lems | vs, sizing, wide feet |
| Oral care | Oral-B iO, Oclean, Laifen, SNOW, Triple Bristle | vs, worth it |
| IPL hair removal | Ulike, Braun Silk-expert | vs, discount code |
| Photo frames & calendars | Skylight Calendar, Skylight Frame, Aura Frames, Hearth Display | vs, subscription |
| Emergency preparedness | ReadyWise, My Patriot Supply, 4Patriots, Survival Frog, Fatal Blackout | reviews, vs, legit |
| Power stations | EcoFlow, Jackery, BLUETTI | vs, for a fridge |
| Action & 360 cameras | Insta360 X5, GoPro | coupon code, vs |
| Psychic & tarot readings | Keen, Kasamba, Purple Garden | reviews, legit, price per minute |
| Time tracking & social tools | Hubstaff, Time Doctor, Metricool, SocialBee, Buffer | vs, pricing |

Rules: casino and betting only for the user's licensed GEOs and 18+; finance niches (exchanges, prop firms, gold IRA) — the platform's rules on financial content must allow it, and pages say "not financial advice"; Temu and coupon niches are a radar for fresh forums and deal communities (Rumer's note), as offers they are a volume game and the programs ban spam.
