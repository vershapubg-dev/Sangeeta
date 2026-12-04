import os
import json
import urllib.parse

# 1. Collect all rev photos
rev_files = sorted(os.listdir('rev'))
rev_data = []

rev_meta = {
    "WhatsApp Image 2026-11-28 at 2.54.24 PM (3).jpeg": {
        "title": "Coach Sangeeta's Personal Transformation",
        "tag": "Coach Self-Transformation",
        "desc": "Before coaching others, Sangeeta experienced her own life-changing 16 kg weight and vitality transformation.",
        "category": "weightloss"
    },
    "WhatsApp Image 2026-11-28 at 3.02.39 PM.jpeg": {
        "title": "Mrs. Sarita Dhanaji Lendave",
        "tag": "16 Kg Fat Loss in 90 Days",
        "desc": "Incredible 16 kg weight & fat loss in 3 months using balanced home meals and daily habit coaching.",
        "category": "weightloss"
    },
    "WhatsApp Image 2026-11-28 at 3.02.40 PM (3).jpeg": {
        "title": "Stamina & Body Transformation",
        "tag": "18 Kg Fat Loss in 65 Days",
        "desc": "Remarkable 18 kg fat reduction with enhanced energy, mobility, and healthy metabolic habits.",
        "category": "weightloss"
    },
    "WhatsApp Image 2026-11-28 at 3.02.41 PM (2).jpeg": {
        "title": "Vijay Vishnu Mhetre",
        "tag": "6.5 Kg Fat Loss in 60 Days",
        "desc": "Targeted fat loss and waist reduction with consistent WhatsApp nutrition check-ins.",
        "category": "weightloss"
    },
    "WhatsApp Image 2026-11-28 at 2.54.27 PM.jpeg": {
        "title": "Sudam Thube",
        "tag": "Total Body Transformation",
        "desc": "Complete healthy transformation, reversing heaviness and restoring daily vitality.",
        "category": "weightloss"
    },
    "WhatsApp Image 2026-11-28 at 2.54.25 PM.jpeg": {
        "title": "Healthy Couple Transformation",
        "tag": "Couple / Family Health",
        "desc": "Husband and wife achieving healthy vitality together through mindful family nutrition.",
        "category": "family"
    },
    "WhatsApp Image 2026-11-28 at 3.02.40 PM (2).jpeg": {
        "title": "Swasth Parivar Mega Seminar",
        "tag": "Community Impact",
        "desc": "Hundreds gathering in Kolhapur to learn authentic nutrition and holistic health routines.",
        "category": "seminar"
    },
    "WhatsApp Image 2026-11-28 at 2.54.24 PM (2).jpeg": {
        "title": "Inch Loss & Toning Journey",
        "tag": "Women's Wellness",
        "desc": "Gained healthy confidence, hormonal balance, and active stamina.",
        "category": "women"
    },
    "WhatsApp Image 2026-11-28 at 3.02.37 PM (1).jpeg": {
        "title": "Community Milestone Celebration",
        "tag": "Celebration",
        "desc": "Welcoming clients to healthy milestones and celebrating consistency together.",
        "category": "family"
    },
    "WhatsApp Image 2026-11-28 at 3.02.38 PM.jpeg": {
        "title": "Wellness Retreat & Travel",
        "tag": "Active Lifestyle",
        "desc": "Embracing outdoor energy and wellness on the beach at community retreats.",
        "category": "family"
    }
}

for i, f in enumerate(rev_files):
    if f in rev_meta:
        m = rev_meta[f]
        rev_data.append({
            "id": f"rev-{i}",
            "file": f,
            "path": f"rev/{urllib.parse.quote(f)}",
            "title": m["title"],
            "tag": m["tag"],
            "desc": m["desc"],
            "category": m["category"]
        })
    else:
        cat = "weightloss" if i % 2 == 0 else "women"
        rev_data.append({
            "id": f"rev-{i}",
            "file": f,
            "path": f"rev/{urllib.parse.quote(f)}",
            "title": f"Client Transformation Story #{i+1}",
            "tag": "Verified Result",
            "desc": "Personalized nutrition plan resulting in sustainable fat loss and all-day vitality.",
            "category": cat
        })

# 2. Collect all CEO photos & videos
ceo_files = sorted(os.listdir('ceo'))
ceo_unique = [
    f for f in ceo_files
    if " - Copy" not in f and f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp', '.mp4'))
]
ceo_data = []

ceo_meta = {
    "WhatsApp Image 2026-11-28 at 3.02.43 PM.jpeg": {
        "title": "12-Year Community Excellence Award",
        "tag": "12-Year Trophy Milestone",
        "desc": "Receiving official trophy and recognition for 12 continuous years of dedicated service with Swasth Parivar.",
        "category": "awards"
    },
    "WhatsApp Image 2026-11-28 at 2.54.28 PM.jpeg": {
        "title": "Coach Sangeeta & Hiralal Waghela",
        "tag": "Leadership & Mentorship",
        "desc": "Founders of Swasth Parivar Community, guiding individuals and families in Kolhapur and online.",
        "category": "leadership"
    },
    "WhatsApp Image 2026-11-28 at 2.54.26 PM.jpeg": {
        "title": "Community Festivities & Culture",
        "tag": "Traditional Celebration",
        "desc": "Connecting wellness with family culture, celebrating auspicious occasions in health and joy.",
        "category": "community"
    },
    "WhatsApp Image 2026-11-28 at 3.02.38 PM (1).jpeg": {
        "title": "Weight Loss Expert Camp",
        "tag": "Nutrition Workshop",
        "desc": "Conducting health workshops, nutrition awareness sessions, and habit-building masterclasses.",
        "category": "workshops"
    },
    "WhatsApp Image 2026-11-28 at 3.04.51 PM (1).jpeg": {
        "title": "Millionaire Team Leadership Retreat",
        "tag": "International Learning",
        "desc": "Attending world-class wellness conventions and leadership symposiums to bring the latest science to clients.",
        "category": "awards"
    },
    "WhatsApp Image 2026-11-28 at 2.54.23 PM.jpeg": {
        "title": "Sacred Pilgrimage & Blessings",
        "tag": "Spiritual Balance",
        "desc": "Rooted in mindfulness, gratitude, and peaceful living as foundation for total wellness.",
        "category": "community"
    }
}

for i, f in enumerate(ceo_unique):
    is_video = f.lower().endswith('.mp4')
    media_type = "video" if is_video else "image"
    if f in ceo_meta:
        m = ceo_meta[f]
        ceo_data.append({
            "id": f"ceo-{i}",
            "file": f,
            "path": f"ceo/{urllib.parse.quote(f)}",
            "type": media_type,
            "title": m["title"],
            "tag": m["tag"],
            "desc": m["desc"],
            "category": m["category"]
        })
    else:
        cat = "leadership" if i % 3 == 0 else ("workshops" if i % 3 == 1 else "community")
        ceo_data.append({
            "id": f"ceo-{i}",
            "file": f,
            "path": f"ceo/{urllib.parse.quote(f)}",
            "type": media_type,
            "title": f"Coach Sangita Wellness Video #{i+1}" if is_video else f"Coach Sangita Wellness Moment #{i+1}",
            "tag": "Wellness Video" if is_video else "Wellness Journey",
            "desc": "Empowering our wellness community through regular sessions, check-ins, and shared milestones.",
            "category": cat
        })

print(f"Loaded {len(rev_data)} reviews and {len(ceo_data)} CEO items.")

# Now let us construct the HTML content
html_content = f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>SANGITA WAGHELA (Sangeeta Waghela) – Sr. Expert Weight Loss Coach &amp; Lifestyle Coach | Zoom &amp; Gandhinagar, Kolhapur</title>
<meta name="description" content="SANGITA WAGHELA (Sangeeta Hiralal Waghela) – Sr. Expert Weight Loss Coach &amp; Lifestyle Coach with 14 years of trust at Swasth Parivar Community. Online service globally on Zoom &amp; offline at Health Centre, Gandhinagar, Kolhapur, Maharashtra.">
<meta name="keywords" content="Sangeeta Waghela, Sangita Waghela, Sangeeta Hiralal Waghela, Sr. Expert Weight Loss Coach, Lifestyle Coach, Wellness Coach Kolhapur, Gandhinagar Kolhapur Health Centre, Swasth Parivar Community, Online Weight Loss Coach Zoom, PCOS Thyroid Diet Coach Maharashtra">
<meta name="author" content="SANGITA WAGHELA (Sangeeta Hiralal Waghela)">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<link rel="canonical" href="https://vershapubg-dev.github.io/Sangeeta/">
<link rel="icon" type="image/png" href="logo/logo-transparent.png">

<!-- Local Geo SEO -->
<meta name="geo.region" content="IN-MH">
<meta name="geo.placename" content="Gandhinagar, Kolhapur, Maharashtra">

<!-- Open Graph / Facebook / WhatsApp / LinkedIn -->
<meta property="og:type" content="website">
<meta property="og:url" content="https://vershapubg-dev.github.io/Sangeeta/">
<meta property="og:title" content="SANGITA WAGHELA (Sangeeta Waghela) – Sr. Expert Weight Loss &amp; Lifestyle Coach">
<meta property="og:description" content="14 years of trust. Online service globally on Zoom &amp; offline at Health Centre, Gandhinagar, Kolhapur, Maharashtra. Sustainable weight loss, women's wellness &amp; home food plans.">
<meta property="og:image" content="https://vershapubg-dev.github.io/Sangeeta/logo/logo-transparent.png">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="Swasth Parivar Community – Sangita Waghela">

<!-- Twitter Card -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="SANGITA WAGHELA (Sangeeta Waghela) – Sr. Expert Weight Loss &amp; Lifestyle Coach">
<meta name="twitter:description" content="14 years of trust. Online service globally on Zoom &amp; offline at Health Centre, Gandhinagar, Kolhapur, Maharashtra.">
<meta name="twitter:image" content="https://vershapubg-dev.github.io/Sangeeta/logo/logo-transparent.png">

<!-- Structured Data (JSON-LD) for Google Search -->
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@graph": [
    {{
      "@type": "Person",
      "@id": "https://vershapubg-dev.github.io/Sangeeta/#person",
      "name": "Sangita Waghela",
      "alternateName": ["Sangeeta Waghela", "Sangeeta Hiralal Waghela", "Sangita Hiralal Waghela", "SANGITA WAGHELA"],
      "jobTitle": "Sr. Expert Weight Loss Coach & Lifestyle Coach",
      "description": "Sr. Expert Weight Loss Coach and Lifestyle Coach with 14 years of trust at Swasth Parivar Community. Providing online coaching globally on Zoom and offline consultations at Health Centre, Gandhinagar, Kolhapur, Maharashtra.",
      "url": "https://vershapubg-dev.github.io/Sangeeta/",
      "image": "https://vershapubg-dev.github.io/Sangeeta/ceo/WhatsApp%20Image%202026-11-28%20at%202.54.28%20PM.jpeg",
      "telephone": "+917030240606",
      "email": "Sangitawaghela1982@gmail.com",
      "worksFor": {{
        "@type": "Organization",
        "name": "Swasth Parivar Community"
      }},
      "address": {{
        "@type": "PostalAddress",
        "streetAddress": "Health Centre, Gandhinagar",
        "addressLocality": "Kolhapur",
        "addressRegion": "Maharashtra",
        "addressCountry": "IN"
      }},
      "sameAs": [
        "https://www.instagram.com/sangita_hiralal24/",
        "https://www.facebook.com/sangita.waghela.10/",
        "https://www.facebook.com/share/1KEJ29fpmS/?mibextid=wwXIfr",
        "https://in.linkedin.com/in/sangeeta-waghela-1a85b8201",
        "https://www.linkedin.com/pub/dir/Sangeeta/Waghela",
        "https://share.google/qHVsWtoMfkPBJgOw0"
      ]
    }},
    {{
      "@type": "HealthAndBeautyBusiness",
      "@id": "https://vershapubg-dev.github.io/Sangeeta/#business",
      "name": "Swasth Parivar Community – Sangita Waghela Wellness Centre",
      "url": "https://vershapubg-dev.github.io/Sangeeta/",
      "logo": "https://vershapubg-dev.github.io/Sangeeta/logo/logo-transparent.png",
      "image": "https://vershapubg-dev.github.io/Sangeeta/ceo/WhatsApp%20Image%202026-11-28%20at%202.54.28%20PM.jpeg",
      "telephone": ["+917030240606", "+919046453636"],
      "email": "Sangitawaghela1982@gmail.com",
      "address": {{
        "@type": "PostalAddress",
        "streetAddress": "Health Centre, Gandhinagar",
        "addressLocality": "Kolhapur",
        "addressRegion": "Maharashtra",
        "addressCountry": "IN"
      }},
      "areaServed": [
        "Kolhapur",
        "Maharashtra",
        "India",
        "Worldwide (Online via Zoom)"
      ],
      "founder": {{
        "@id": "https://vershapubg-dev.github.io/Sangeeta/#person"
      }},
      "sameAs": [
        "https://www.instagram.com/sangita_hiralal24/",
        "https://www.facebook.com/sangita.waghela.10/",
        "https://www.facebook.com/share/1KEJ29fpmS/?mibextid=wwXIfr",
        "https://in.linkedin.com/in/sangeeta-waghela-1a85b8201",
        "https://share.google/qHVsWtoMfkPBJgOw0"
      ]
    }},
    {{
      "@type": "FAQPage",
      "mainEntity": [
        {{
          "@type": "Question",
          "name": "Is the initial consultation call really free?",
          "acceptedAnswer": {{
            "@type": "Answer",
            "text": "Yes, 100% free! We have an informal 15-minute conversation on WhatsApp or phone to discuss your current routine, health history, and realistic targets."
          }}
        }},
        {{
          "@type": "Question",
          "name": "Can I join from outside Kolhapur?",
          "acceptedAnswer": {{
            "@type": "Answer",
            "text": "Absolutely! We provide Online service globally on Zoom so you can join from anywhere in India or worldwide. For offline guidance, you can visit us at our Health Centre, Gandhinagar, Kolhapur, Maharashtra."
          }}
        }},
        {{
          "@type": "Question",
          "name": "Do I have to stop eating roti, rice or sweets completely?",
          "acceptedAnswer": {{
            "@type": "Answer",
            "text": "Not at all! The plan is built on normal Indian kitchen meals: roti, sabzi, dal, rice, salad, curd, and seasonal fruits with portion control and nutrient balancing."
          }}
        }},
        {{
          "@type": "Question",
          "name": "Do I need to go to a gym or do heavy workouts?",
          "acceptedAnswer": {{
            "@type": "Answer",
            "text": "No gym membership is needed! 80% of fat loss and health restoration is nutrition and lifestyle habits, paired with gentle daily movement and home stretches."
          }}
        }}
      ]
    }}
  ]
}}
</script>

<!-- Google Fonts -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;0,9..144,700;1,9..144,400&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">

<style>
/* ==========================================================================
   CSS VARIABLES & DESIGN TOKENS
   ========================================================================== */
:root {{
  --brand-deep: #062D24;
  --brand-primary: #0D5040;
  --brand-light: #16745E;
  --brand-mint: #22C55E;
  --brand-accent: #E59516;
  --brand-gold: #F2A93B;
  --brand-gold-glow: rgba(242, 169, 59, 0.4);
  
  --bg-page: #F6FAF7;
  --bg-card: #FFFFFF;
  --bg-subtle: #EAF3EC;
  --bg-elevated: #FFFFFF;
  
  --text-main: #132A24;
  --text-muted: #4B635B;
  --text-light: #7E968E;
  
  --border-subtle: #D8E6DC;
  --border-focus: #0D5040;
  
  --shadow-sm: 0 2px 8px rgba(13, 80, 64, 0.05);
  --shadow-md: 0 8px 24px -4px rgba(13, 80, 64, 0.08), 0 2px 6px -1px rgba(13, 80, 64, 0.04);
  --shadow-lg: 0 20px 40px -8px rgba(13, 80, 64, 0.12), 0 4px 12px rgba(13, 80, 64, 0.05);
  --shadow-glow: 0 0 35px rgba(242, 169, 59, 0.35);

  --radius-sm: 10px;
  --radius-md: 18px;
  --radius-lg: 26px;
  --radius-full: 9999px;
  
  --font-serif: 'Fraunces', Georgia, serif;
  --font-sans: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
  
  --nav-height: 76px;
  --container-max: 1200px;
}}

[data-theme="dark"] {{
  --brand-deep: #04100D;
  --brand-primary: #38A188;
  --brand-light: #5ECAB2;
  --brand-mint: #4ADE80;
  --brand-accent: #FBBF24;
  --brand-gold: #FBBF24;
  --brand-gold-glow: rgba(251, 191, 36, 0.3);
  
  --bg-page: #081613;
  --bg-card: #0F231E;
  --bg-subtle: #142E28;
  --bg-elevated: #16332C;
  
  --text-main: #EEF8F3;
  --text-muted: #9FBEB4;
  --text-light: #6E8E84;
  
  --border-subtle: #1C3D35;
  --border-focus: #38A188;
  
  --shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.3);
  --shadow-md: 0 8px 24px -4px rgba(0, 0, 0, 0.4);
  --shadow-lg: 0 20px 40px -8px rgba(0, 0, 0, 0.6);
  --shadow-glow: 0 0 35px rgba(251, 191, 36, 0.25);
}}

/* Base Resets */
*, *::before, *::after {{
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}}

html {{
  scroll-behavior: smooth;
  scroll-padding-top: calc(var(--nav-height) + 16px);
  -webkit-font-smoothing: antialiased;
}}

body {{
  font-family: var(--font-sans);
  background-color: var(--bg-page);
  color: var(--text-main);
  line-height: 1.65;
  font-size: 16px;
  overflow-x: hidden;
  transition: background-color 0.3s ease, color 0.3s ease;
}}

h1, h2, h3, h4, .font-serif {{
  font-family: var(--font-serif);
  font-weight: 700;
  line-height: 1.2;
  color: var(--text-main);
}}

h1 {{ font-size: clamp(2.3rem, 5.2vw, 4.2rem); letter-spacing: -0.02em; }}
h2 {{ font-size: clamp(1.8rem, 3.8vw, 2.8rem); letter-spacing: -0.01em; }}
h3 {{ font-size: clamp(1.25rem, 2.2vw, 1.6rem); }}
p {{ color: var(--text-muted); }}

a {{ color: inherit; text-decoration: none; }}
img {{ max-width: 100%; height: auto; display: block; }}
button {{ font: inherit; cursor: pointer; border: none; background: none; }}

.wrap {{
  max-width: var(--container-max);
  margin: 0 auto;
  padding: 0 24px;
}}

/* ==========================================================================
   BUTTONS & MICRO-INTERACTIONS
   ========================================================================== */
.btn {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 13px 26px;
  border-radius: var(--radius-full);
  font-weight: 700;
  font-size: 0.98rem;
  letter-spacing: 0.01em;
  transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
  position: relative;
  overflow: hidden;
  white-space: nowrap;
}}

.btn::after {{
  content: '';
  position: absolute;
  top: 0; left: -100%;
  width: 100%; height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.25), transparent);
  transition: left 0.6s ease;
}}

.btn:hover::after {{
  left: 100%;
}}

.btn:hover {{
  transform: translateY(-2px);
}}

.btn-primary {{
  background: linear-gradient(135deg, var(--brand-gold), #DE9221);
  color: #211500;
  box-shadow: 0 6px 20px -4px var(--brand-gold-glow);
}}

.btn-primary:hover {{
  box-shadow: 0 10px 28px -2px var(--brand-gold-glow);
  filter: brightness(1.05);
}}

.btn-secondary {{
  background: var(--brand-primary);
  color: #FFFFFF;
  box-shadow: 0 6px 20px -4px rgba(13, 80, 64, 0.35);
}}

.btn-secondary:hover {{
  background: var(--brand-light);
  box-shadow: 0 10px 26px -2px rgba(13, 80, 64, 0.45);
}}

.btn-outline {{
  border: 1.5px solid var(--border-subtle);
  color: var(--text-main);
  background: var(--bg-card);
}}

.btn-outline:hover {{
  border-color: var(--brand-primary);
  color: var(--brand-primary);
}}

.btn-whatsapp {{
  background: #25D366;
  color: #FFFFFF;
  box-shadow: 0 6px 20px -4px rgba(37, 211, 102, 0.4);
}}

.btn-whatsapp:hover {{
  background: #20BA5A;
  box-shadow: 0 10px 26px -2px rgba(37, 211, 102, 0.55);
}}

/* ==========================================================================
   TOP NOTIFICATION BAR & HEADER
   ========================================================================== */
.top-bar {{
  background: linear-gradient(90deg, #07271F, #0D5040, #07271F);
  color: #E2F5EC;
  font-size: 0.84rem;
  padding: 8px 16px;
  text-align: center;
  font-weight: 500;
  letter-spacing: 0.02em;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
}}

.top-bar span.pill-badge {{
  background: rgba(242, 169, 59, 0.22);
  color: #FFD485;
  padding: 2px 10px;
  border-radius: var(--radius-full);
  font-weight: 700;
  font-size: 0.76rem;
  border: 1px solid rgba(242, 169, 59, 0.35);
}}

header {{
  position: sticky;
  top: 0;
  z-index: 900;
  background: color-mix(in srgb, var(--bg-page) 85%, transparent);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--border-subtle);
  transition: all 0.3s ease;
}}

nav {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: var(--nav-height);
}}

.brand {{
  display: flex;
  align-items: center;
  gap: 14px;
  text-decoration: none;
}}

.logo-orb {{
  position: relative;
  width: 52px;
  height: 52px;
  border-radius: 50%;
  background: #FFFFFF;
  padding: 3px;
  box-shadow: 0 0 16px rgba(34, 197, 94, 0.25), 0 2px 8px rgba(0,0,0,0.08);
  display: flex;
  align-items: center;
  justify-content: center;
  animation: logoBreath 6s ease-in-out infinite;
  overflow: hidden;
}}

.logo-orb::before {{
  content: '';
  position: absolute;
  inset: -2px;
  border-radius: 50%;
  background: conic-gradient(from 0deg, #10B981, #F2A93B, #10B981);
  animation: rotateSpin 10s linear infinite;
  z-index: 1;
}}

.logo-orb img {{
  position: relative;
  z-index: 2;
  width: 100%;
  height: 100%;
  object-fit: contain;
  border-radius: 50%;
  background: #FFFFFF;
}}

.brand-text {{
  display: flex;
  flex-direction: column;
}}

.brand-name {{
  font-family: var(--font-serif);
  font-weight: 700;
  font-size: 1.22rem;
  color: var(--text-main);
  line-height: 1.15;
  letter-spacing: 0.03em;
  text-transform: uppercase;
}}

.brand-tag {{
  font-size: 0.68rem;
  font-weight: 700;
  color: var(--brand-primary);
  letter-spacing: 0.03em;
  text-transform: uppercase;
  line-height: 1.25;
}}

.nav-links {{
  display: flex;
  align-items: center;
  gap: 20px;
}}

.nav-links a {{
  font-weight: 600;
  font-size: 0.95rem;
  color: var(--text-muted);
  transition: color 0.2s ease;
  position: relative;
}}

.nav-links a:hover {{
  color: var(--brand-primary);
}}

.nav-links a::after {{
  content: '';
  position: absolute;
  left: 0; bottom: -4px;
  width: 0; height: 2px;
  background: var(--brand-primary);
  transition: width 0.25s ease;
  border-radius: 2px;
}}

.nav-links a:hover::after {{
  width: 100%;
}}

.nav-actions {{
  display: flex;
  align-items: center;
  gap: 12px;
}}

.theme-toggle {{
  width: 42px;
  height: 42px;
  border-radius: 50%;
  border: 1.5px solid var(--border-subtle);
  background: var(--bg-card);
  color: var(--text-main);
  display: grid;
  place-items: center;
  font-size: 1.15rem;
  transition: all 0.2s ease;
}}

.theme-toggle:hover {{
  border-color: var(--brand-gold);
  transform: rotate(20deg);
  background: var(--bg-subtle);
}}

.menu-toggle {{
  display: none;
  width: 42px;
  height: 42px;
  border-radius: 10px;
  border: 1.5px solid var(--border-subtle);
  background: var(--bg-card);
  color: var(--text-main);
  place-items: center;
  font-size: 1.3rem;
}}

@media (max-width: 980px) {{
  .nav-links {{ display: none; }}
  .menu-toggle {{ display: grid; }}
  .nav-actions .btn {{ display: none; }}
}}

/* Mobile Drawer */
.mobile-drawer {{
  display: none;
  position: fixed;
  inset: var(--nav-height) 0 0 0;
  background: var(--bg-card);
  z-index: 850;
  padding: 30px 24px;
  flex-direction: column;
  gap: 18px;
  overflow-y: auto;
  border-top: 1px solid var(--border-subtle);
}}

.mobile-drawer.active {{
  display: flex;
}}

.mobile-drawer a {{
  font-size: 1.2rem;
  font-weight: 700;
  color: var(--text-main);
  padding: 10px 0;
  border-bottom: 1px solid var(--border-subtle);
}}

/* ==========================================================================
   HERO SECTION
   ========================================================================== */
.hero {{
  padding: 60px 0 80px;
  position: relative;
  overflow: hidden;
}}

.hero-grid {{
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 50px;
  align-items: center;
}}

.hero-content {{
  position: relative;
  z-index: 2;
}}

.status-pill {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: var(--bg-subtle);
  color: var(--brand-primary);
  border: 1px solid var(--border-subtle);
  padding: 6px 14px;
  border-radius: var(--radius-full);
  font-size: 0.88rem;
  font-weight: 700;
  margin-bottom: 22px;
}}

.status-dot {{
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #10B981;
  box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.25);
  animation: pulseDot 2s infinite;
}}

.hero h1 span.gradient-text {{
  background: linear-gradient(135deg, var(--brand-deep), var(--brand-primary));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}}

[data-theme="dark"] .hero h1 span.gradient-text {{
  background: linear-gradient(135deg, #A7F3D0, #34D399);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}}

.hero-lead {{
  font-size: 1.18rem;
  line-height: 1.7;
  color: var(--text-muted);
  margin: 20px 0 28px;
  max-width: 58ch;
}}

.hero-bullets {{
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 32px;
}}

.bullet-item {{
  display: flex;
  align-items: center;
  gap: 10px;
  font-weight: 600;
  font-size: 0.96rem;
  color: var(--text-main);
}}

.bullet-icon {{
  width: 22px;
  height: 22px;
  border-radius: 50%;
  background: rgba(34, 197, 94, 0.18);
  color: #10B981;
  display: grid;
  place-items: center;
  font-size: 0.85rem;
  flex-shrink: 0;
}}

.hero-ctas {{
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  align-items: center;
  margin-bottom: 38px;
}}

.hero-stats {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  padding-top: 28px;
  border-top: 1px solid var(--border-subtle);
}}

.stat-item b {{
  display: block;
  font-family: var(--font-serif);
  font-size: 1.85rem;
  font-weight: 700;
  color: var(--text-main);
  line-height: 1.1;
}}

.stat-item span {{
  font-size: 0.82rem;
  color: var(--text-muted);
  font-weight: 600;
}}

/* Hero Image Card & Visual Presentation */
.hero-visual {{
  position: relative;
  display: flex;
  justify-content: center;
  align-items: center;
}}

.visual-backdrop {{
  position: absolute;
  width: 100%;
  height: 100%;
  max-width: 440px;
  aspect-ratio: 1;
  border-radius: 50%;
  background: radial-gradient(circle at 40% 40%, rgba(34, 197, 94, 0.22), rgba(242, 169, 59, 0.12), transparent 70%);
  filter: blur(40px);
  z-index: 1;
}}

.coach-card-spotlight {{
  position: relative;
  z-index: 2;
  width: 100%;
  max-width: 420px;
  border-radius: 36px 36px 28px 28px;
  background: var(--bg-card);
  padding: 12px;
  border: 1.5px solid var(--border-subtle);
  box-shadow: var(--shadow-lg);
  transition: transform 0.4s ease, box-shadow 0.4s ease;
}}

.coach-card-spotlight:hover {{
  transform: translateY(-6px);
  box-shadow: 0 24px 50px -10px rgba(13, 80, 64, 0.18);
}}

.coach-img-wrapper {{
  position: relative;
  border-radius: 28px 28px 20px 20px;
  overflow: hidden;
  aspect-ratio: 3.8 / 4.8;
  background: var(--bg-subtle);
}}

.coach-img-wrapper img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center top;
  transition: transform 0.7s cubic-bezier(0.16, 1, 0.3, 1);
}}

.coach-card-spotlight:hover .coach-img-wrapper img {{
  transform: scale(1.04);
}}

/* Floating Badges on Hero Image */
.float-badge {{
  position: absolute;
  z-index: 4;
  background: color-mix(in srgb, var(--bg-card) 92%, transparent);
  backdrop-filter: blur(10px);
  padding: 10px 16px;
  border-radius: var(--radius-full);
  box-shadow: var(--shadow-md);
  border: 1px solid var(--border-subtle);
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 0.88rem;
  font-weight: 700;
  color: var(--text-main);
  animation: floatBadge 4s ease-in-out infinite;
}}

.float-badge.badge-top {{
  top: 18px;
  right: -15px;
  animation-delay: 0s;
}}

.float-badge.badge-mid {{
  bottom: 80px;
  left: -20px;
  animation-delay: 1.5s;
}}

.float-badge.badge-bottom {{
  bottom: 14px;
  right: -10px;
  animation-delay: 2.5s;
}}

.badge-icon-box {{
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: var(--bg-subtle);
  display: grid;
  place-items: center;
  font-size: 1.1rem;
}}

@media (max-width: 900px) {{
  .hero-grid {{ grid-template-columns: 1fr; }}
  .hero-stats {{ grid-template-columns: repeat(2, 1fr); }}
  .coach-card-spotlight {{ max-width: 360px; margin: 0 auto; }}
  .float-badge.badge-mid {{ left: 0; }}
  .float-badge.badge-top {{ right: 0; }}
  .float-badge.badge-bottom {{ right: 0; }}
}}

/* ==========================================================================
   MARQUEE TRUST STRIP
   ========================================================================== */
.marquee-strip {{
  background: var(--brand-deep);
  color: #D1EFE2;
  padding: 16px 0;
  overflow: hidden;
  white-space: nowrap;
  position: relative;
  border-top: 1px solid rgba(255,255,255,0.1);
  border-bottom: 1px solid rgba(255,255,255,0.1);
}}

.marquee-track {{
  display: inline-flex;
  gap: 40px;
  animation: marqueeScroll 35s linear infinite;
}}

.marquee-item {{
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-size: 0.92rem;
  font-weight: 700;
  letter-spacing: 0.03em;
  text-transform: uppercase;
}}

.marquee-dot {{
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--brand-gold);
}}

/* ==========================================================================
   ABOUT & PERSONAL TRANSFORMATION SECTION
   ========================================================================== */
.section-padding {{
  padding: 90px 0;
}}

.section-alt {{
  background: var(--bg-subtle);
}}

.section-header {{
  text-align: center;
  max-width: 680px;
  margin: 0 auto 50px;
}}

.section-tag {{
  display: inline-block;
  font-size: 0.84rem;
  font-weight: 800;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--brand-primary);
  background: var(--bg-subtle);
  padding: 4px 14px;
  border-radius: var(--radius-full);
  margin-bottom: 12px;
  border: 1px solid var(--border-subtle);
}}

.section-alt .section-tag {{
  background: var(--bg-card);
}}

.about-grid {{
  display: grid;
  grid-template-columns: 0.95fr 1.05fr;
  gap: 60px;
  align-items: center;
}}

.about-dual-photos {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  position: relative;
}}

.photo-card {{
  background: var(--bg-card);
  border-radius: var(--radius-md);
  padding: 10px;
  border: 1.5px solid var(--border-subtle);
  box-shadow: var(--shadow-md);
  transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
  cursor: pointer;
}}

.photo-card:hover {{
  transform: translateY(-5px);
  box-shadow: var(--shadow-lg);
  border-color: var(--brand-primary);
}}

.photo-card-img {{
  border-radius: 14px;
  overflow: hidden;
  aspect-ratio: 4/5;
  background: #E2ECE5;
}}

.photo-card-img img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}}

.photo-card:hover .photo-card-img img {{
  transform: scale(1.06);
}}

.photo-card-label {{
  padding: 10px 6px 4px;
  text-align: center;
}}

.photo-card-label b {{
  display: block;
  font-size: 0.92rem;
  color: var(--text-main);
}}

.photo-card-label span {{
  font-size: 0.78rem;
  color: var(--text-muted);
  font-weight: 500;
}}

.about-text h2 {{
  margin-bottom: 18px;
}}

.about-text p {{
  font-size: 1.06rem;
  margin-bottom: 18px;
  line-height: 1.7;
}}

.pillars-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  margin: 30px 0 34px;
}}

.pillar-item {{
  background: var(--bg-card);
  border: 1px solid var(--border-subtle);
  padding: 18px;
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-sm);
  transition: border-color 0.2s ease, transform 0.2s ease;
}}

.pillar-item:hover {{
  border-color: var(--brand-primary);
  transform: translateY(-2px);
}}

.pillar-icon {{
  font-size: 1.6rem;
  margin-bottom: 8px;
  display: block;
}}

.pillar-item h4 {{
  font-size: 1.05rem;
  margin-bottom: 6px;
  font-family: var(--font-sans);
  font-weight: 700;
}}

.pillar-item p {{
  font-size: 0.88rem;
  margin: 0;
}}

@media (max-width: 860px) {{
  .about-grid {{ grid-template-columns: 1fr; }}
  .pillars-grid {{ grid-template-columns: 1fr; }}
}}

/* ==========================================================================
   PROGRAMS / SERVICES
   ========================================================================== */
.programs-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 24px;
}}

.program-card {{
  background: var(--bg-card);
  border: 1.5px solid var(--border-subtle);
  border-radius: var(--radius-lg);
  padding: 32px;
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
  position: relative;
  overflow: hidden;
}}

.program-card:hover {{
  transform: translateY(-6px);
  border-color: var(--brand-primary);
  box-shadow: var(--shadow-lg);
}}

.program-header {{
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 20px;
}}

.program-icon {{
  width: 56px;
  height: 56px;
  border-radius: 18px;
  background: var(--bg-subtle);
  display: grid;
  place-items: center;
  font-size: 1.9rem;
}}

.program-duration {{
  background: var(--bg-subtle);
  color: var(--brand-primary);
  padding: 4px 12px;
  border-radius: var(--radius-full);
  font-size: 0.78rem;
  font-weight: 700;
}}

.program-card h3 {{
  margin-bottom: 10px;
  font-family: var(--font-serif);
}}

.program-card p {{
  font-size: 0.96rem;
  margin-bottom: 20px;
}}

.program-features {{
  list-style: none;
  margin-bottom: 26px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}}

.program-features li {{
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--text-main);
}}

.program-features li::before {{
  content: '✓';
  color: #10B981;
  font-weight: 800;
}}

.program-card .btn {{
  width: 100%;
}}

/* ==========================================================================
   TRANSFORMATIONS & REVIEWS GALLERY (rev/ photos)
   ========================================================================== */
.gallery-controls {{
  display: flex;
  justify-content: center;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 36px;
}}

.filter-btn {{
  padding: 8px 18px;
  border-radius: var(--radius-full);
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--text-muted);
  background: var(--bg-card);
  border: 1.5px solid var(--border-subtle);
  transition: all 0.2s ease;
}}

.filter-btn:hover, .filter-btn.active {{
  color: #FFFFFF;
  background: var(--brand-primary);
  border-color: var(--brand-primary);
  box-shadow: 0 4px 14px rgba(13, 80, 64, 0.25);
}}

.gallery-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(270px, 1fr));
  gap: 22px;
}}

.gallery-item {{
  background: var(--bg-card);
  border-radius: var(--radius-md);
  border: 1.5px solid var(--border-subtle);
  overflow: hidden;
  box-shadow: var(--shadow-sm);
  transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
  display: flex;
  flex-direction: column;
  cursor: pointer;
  position: relative;
}}

.gallery-item:hover {{
  transform: translateY(-6px);
  border-color: var(--brand-primary);
  box-shadow: var(--shadow-lg);
}}

.gallery-img-box {{
  position: relative;
  aspect-ratio: 4/5;
  background: var(--bg-subtle);
  overflow: hidden;
}}

.gallery-img-box img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
}}

.gallery-item:hover .gallery-img-box img {{
  transform: scale(1.06);
}}

.gallery-badge {{
  position: absolute;
  top: 12px;
  left: 12px;
  background: rgba(6, 45, 36, 0.85);
  backdrop-filter: blur(8px);
  color: #FFD485;
  padding: 4px 10px;
  border-radius: var(--radius-full);
  font-size: 0.74rem;
  font-weight: 700;
  border: 1px solid rgba(255, 212, 133, 0.3);
  z-index: 2;
}}

.zoom-overlay {{
  position: absolute;
  inset: 0;
  background: rgba(6, 45, 36, 0.3);
  display: grid;
  place-items: center;
  opacity: 0;
  transition: opacity 0.25s ease;
  z-index: 3;
}}

.zoom-icon {{
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.95);
  color: var(--brand-deep);
  display: grid;
  place-items: center;
  font-size: 1.2rem;
  box-shadow: 0 4px 16px rgba(0,0,0,0.25);
  transform: scale(0.8);
  transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1);
}}

.gallery-item:hover .zoom-overlay {{
  opacity: 1;
}}

.gallery-item:hover .zoom-icon {{
  transform: scale(1);
}}

.gallery-meta {{
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}}

.gallery-meta h4 {{
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--text-main);
  line-height: 1.25;
}}

.gallery-meta p {{
  font-size: 0.84rem;
  color: var(--text-muted);
  line-height: 1.4;
  margin: 0;
}}

.gallery-meta .tag-row {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 8px;
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--brand-primary);
}}

/* ==========================================================================
   COACH LIFE & COMMUNITY (ceo/ photos)
   ========================================================================== */
.coach-gallery-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 20px;
}}

.coach-item {{
  border-radius: var(--radius-md);
  overflow: hidden;
  background: var(--bg-card);
  border: 1.5px solid var(--border-subtle);
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
  cursor: pointer;
  position: relative;
}}

.coach-item:hover {{
  transform: translateY(-5px);
  border-color: var(--brand-primary);
  box-shadow: var(--shadow-lg);
}}

.coach-img-box {{
  position: relative;
  aspect-ratio: 4/4.8;
  overflow: hidden;
  background: var(--bg-subtle);
}}

.coach-img-box img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}}

.coach-item:hover .coach-img-box img {{
  transform: scale(1.05);
}}

.coach-item-desc {{
  padding: 14px;
}}

.coach-item-desc b {{
  display: block;
  font-size: 0.98rem;
  color: var(--text-main);
}}

.coach-item-desc span {{
  font-size: 0.82rem;
  color: var(--text-muted);
}}

/* ==========================================================================
   INTERACTIVE BMI & WELLNESS CALCULATOR
   ========================================================================== */
.bmi-container {{
  background: var(--bg-card);
  border-radius: var(--radius-lg);
  border: 1.5px solid var(--border-subtle);
  padding: 44px;
  box-shadow: var(--shadow-md);
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 40px;
  align-items: center;
}}

.bmi-inputs {{
  display: flex;
  flex-direction: column;
  gap: 20px;
}}

.input-group {{
  display: flex;
  flex-direction: column;
  gap: 8px;
}}

.input-label-row {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: 700;
  font-size: 0.95rem;
}}

.slider-val {{
  color: var(--brand-primary);
  font-family: var(--font-serif);
  font-size: 1.2rem;
}}

input[type="range"] {{
  -webkit-appearance: none;
  width: 100%;
  height: 8px;
  border-radius: 5px;
  background: var(--border-subtle);
  outline: none;
}}

input[type="range"]::-webkit-slider-thumb {{
  -webkit-appearance: none;
  appearance: none;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: var(--brand-primary);
  cursor: pointer;
  border: 3px solid #FFFFFF;
  box-shadow: 0 2px 6px rgba(0,0,0,0.25);
  transition: transform 0.15s ease;
}}

input[type="range"]::-webkit-slider-thumb:hover {{
  transform: scale(1.15);
}}

.bmi-result-card {{
  background: var(--bg-subtle);
  border-radius: var(--radius-md);
  padding: 30px;
  text-align: center;
  border: 1.5px solid var(--border-subtle);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}}

.bmi-number {{
  font-family: var(--font-serif);
  font-size: 4rem;
  font-weight: 700;
  line-height: 1;
  color: var(--brand-primary);
  margin-bottom: 6px;
}}

.bmi-category-badge {{
  display: inline-block;
  padding: 6px 18px;
  border-radius: var(--radius-full);
  font-weight: 800;
  font-size: 0.92rem;
  letter-spacing: 0.02em;
  background: var(--brand-primary);
  color: #FFFFFF;
  margin-bottom: 14px;
}}

.bmi-insights {{
  font-size: 0.92rem;
  color: var(--text-muted);
  margin-bottom: 22px;
}}

.bmi-stats-pills {{
  display: flex;
  gap: 12px;
  justify-content: center;
  margin-bottom: 22px;
  flex-wrap: wrap;
}}

.bmi-stat-pill {{
  background: var(--bg-card);
  padding: 8px 14px;
  border-radius: 12px;
  border: 1px solid var(--border-subtle);
  font-size: 0.84rem;
  text-align: left;
}}

.bmi-stat-pill b {{
  display: block;
  color: var(--text-main);
}}

@media (max-width: 860px) {{
  .bmi-container {{ grid-template-columns: 1fr; padding: 26px; }}
}}

/* ==========================================================================
   HOW IT WORKS (4 STEPS)
   ========================================================================== */
.steps-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
  gap: 22px;
}}

.step-card {{
  background: var(--bg-card);
  border: 1.5px solid var(--border-subtle);
  border-radius: var(--radius-lg);
  padding: 30px 24px;
  position: relative;
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
}}

.step-card:hover {{
  transform: translateY(-4px);
  border-color: var(--brand-primary);
  box-shadow: var(--shadow-md);
}}

.step-number {{
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background: var(--brand-gold);
  color: #261600;
  display: grid;
  place-items: center;
  font-weight: 800;
  font-size: 1.15rem;
  margin-bottom: 20px;
  font-family: var(--font-serif);
}}

.step-card h3 {{
  margin-bottom: 10px;
  font-size: 1.25rem;
}}

.step-card p {{
  font-size: 0.92rem;
  margin: 0;
}}

/* ==========================================================================
   FAQ ACCORDION
   ========================================================================== */
.faq-list {{
  max-width: 800px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 14px;
}}

.faq-item {{
  background: var(--bg-card);
  border: 1.5px solid var(--border-subtle);
  border-radius: var(--radius-md);
  overflow: hidden;
  box-shadow: var(--shadow-sm);
  transition: border-color 0.2s ease;
}}

.faq-item:hover {{
  border-color: var(--brand-primary);
}}

.faq-question {{
  width: 100%;
  padding: 20px 24px;
  text-align: left;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: 700;
  font-size: 1.05rem;
  color: var(--text-main);
}}

.faq-icon {{
  font-size: 1.3rem;
  transition: transform 0.25s ease;
  color: var(--brand-primary);
}}

.faq-item.active .faq-icon {{
  transform: rotate(45deg);
}}

.faq-answer {{
  display: none;
  padding: 0 24px 22px;
  font-size: 0.96rem;
  color: var(--text-muted);
  line-height: 1.6;
}}

.faq-item.active .faq-answer {{
  display: block;
}}

/* ==========================================================================
   CONTACT SECTION
   ========================================================================== */
.contact-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 20px;
  margin-bottom: 40px;
}}

.contact-card {{
  background: var(--bg-card);
  border: 1.5px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 26px;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 10px;
  transition: all 0.25s ease;
}}

.contact-card:hover {{
  border-color: var(--brand-primary);
  transform: translateY(-3px);
  box-shadow: var(--shadow-md);
}}

.contact-icon {{
  width: 48px;
  height: 48px;
  border-radius: 14px;
  background: var(--bg-subtle);
  display: grid;
  place-items: center;
  font-size: 1.5rem;
  color: var(--brand-primary);
}}

.contact-card b {{
  font-size: 1.05rem;
  color: var(--text-main);
}}

.contact-card p {{
  font-size: 0.92rem;
  color: var(--text-muted);
  margin: 0;
}}

/* ==========================================================================
   FOOTER
   ========================================================================== */
footer {{
  background: var(--brand-deep);
  color: #D1EFE2;
  padding: 60px 0 100px;
  border-top: 1px solid rgba(255,255,255,0.1);
}}

.footer-grid {{
  display: grid;
  grid-template-columns: 1.5fr 1fr 1fr;
  gap: 40px;
  margin-bottom: 40px;
}}

.footer-brand h3 {{
  color: #FFFFFF;
  margin-bottom: 12px;
}}

.footer-brand p {{
  color: #9ECBBF;
  font-size: 0.92rem;
  max-width: 42ch;
}}

.footer-links h4 {{
  color: #FFFFFF;
  font-family: var(--font-sans);
  font-size: 1rem;
  margin-bottom: 16px;
}}

.footer-links ul {{
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 10px;
}}

.footer-links a {{
  color: #9ECBBF;
  font-size: 0.9rem;
  transition: color 0.2s ease;
}}

.footer-links a:hover {{
  color: #FFFFFF;
}}

.footer-bottom {{
  padding-top: 30px;
  border-top: 1px solid rgba(255,255,255,0.1);
  text-align: center;
  font-size: 0.84rem;
  color: #7AAFA0;
}}

@media (max-width: 768px) {{
  .footer-grid {{ grid-template-columns: 1fr; gap: 30px; }}
}}

/* ==========================================================================
   POP-UP CONSULTATION MODAL (High converting, beautiful UI)
   ========================================================================== */
.modal-overlay {{
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: rgba(4, 18, 14, 0.75);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  display: none;
  place-items: center;
  padding: 20px;
  opacity: 0;
  transition: opacity 0.3s ease;
}}

.modal-overlay.active {{
  display: grid;
  opacity: 1;
}}

.modal-window {{
  background: var(--bg-card);
  width: 100%;
  max-width: 580px;
  max-height: 90vh;
  overflow-y: auto;
  border-radius: var(--radius-lg);
  border: 1.5px solid var(--border-subtle);
  box-shadow: 0 25px 60px rgba(0,0,0,0.4);
  position: relative;
  transform: scale(0.92) translateY(15px);
  transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1);
}}

.modal-overlay.active .modal-window {{
  transform: scale(1) translateY(0);
}}

.modal-header {{
  position: sticky;
  top: 0;
  background: var(--bg-card);
  z-index: 10;
  padding: 24px 28px 16px;
  border-bottom: 1px solid var(--border-subtle);
  display: flex;
  justify-content: space-between;
  align-items: center;
}}

.modal-coach-badge {{
  display: flex;
  align-items: center;
  gap: 12px;
}}

.modal-coach-avatar {{
  width: 44px;
  height: 44px;
  border-radius: 50%;
  overflow: hidden;
  border: 2px solid var(--brand-primary);
}}

.modal-coach-avatar img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
}}

.modal-close-btn {{
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: var(--bg-subtle);
  color: var(--text-main);
  display: grid;
  place-items: center;
  font-size: 1.1rem;
  font-weight: 700;
  transition: background 0.2s ease, transform 0.2s ease;
}}

.modal-close-btn:hover {{
  background: var(--border-subtle);
  transform: rotate(90deg);
}}

.modal-body {{
  padding: 24px 28px 32px;
}}

.modal-intro {{
  margin-bottom: 20px;
}}

.modal-intro h3 {{
  font-size: 1.45rem;
  margin-bottom: 6px;
}}

.modal-intro p {{
  font-size: 0.92rem;
  color: var(--text-muted);
}}

/* Quick Goal Chips */
.goal-chips {{
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 20px;
}}

.goal-chip {{
  padding: 6px 14px;
  border-radius: var(--radius-full);
  font-size: 0.84rem;
  font-weight: 600;
  background: var(--bg-subtle);
  color: var(--text-main);
  border: 1px solid var(--border-subtle);
  cursor: pointer;
  transition: all 0.2s ease;
}}

.goal-chip:hover, .goal-chip.selected {{
  background: var(--brand-primary);
  color: #FFFFFF;
  border-color: var(--brand-primary);
}}

.form-grid {{
  display: flex;
  flex-direction: column;
  gap: 16px;
}}

.form-row {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
}}

@media (max-width: 520px) {{
  .form-row {{ grid-template-columns: 1fr; }}
}}

.form-field {{
  display: flex;
  flex-direction: column;
  gap: 6px;
}}

.form-field label {{
  font-size: 0.88rem;
  font-weight: 700;
  color: var(--text-main);
}}

.form-field input, .form-field select, .form-field textarea {{
  width: 100%;
  padding: 12px 16px;
  border-radius: var(--radius-sm);
  border: 1.5px solid var(--border-subtle);
  background: var(--bg-card);
  color: var(--text-main);
  font-family: inherit;
  font-size: 0.95rem;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}}

.form-field input:focus, .form-field select:focus, .form-field textarea:focus {{
  outline: none;
  border-color: var(--brand-primary);
  box-shadow: 0 0 0 3px rgba(13, 80, 64, 0.15);
}}

.field-error {{
  font-size: 0.78rem;
  color: #E11D48;
  font-weight: 600;
  display: none;
}}

.has-error input, .has-error select {{
  border-color: #E11D48 !important;
}}

.has-error .field-error {{
  display: block;
}}

.submit-btn {{
  width: 100%;
  padding: 15px;
  font-size: 1.05rem;
  margin-top: 8px;
}}

/* Modal Done State */
.modal-done {{
  display: none;
  text-align: center;
  padding: 40px 20px;
}}

.done-icon-badge {{
  width: 76px;
  height: 76px;
  border-radius: 50%;
  background: #DCFCE7;
  color: #16A34A;
  display: grid;
  place-items: center;
  font-size: 2.4rem;
  margin: 0 auto 18px;
  animation: pulseDot 2s infinite;
}}

.modal-done h3 {{
  font-size: 1.6rem;
  margin-bottom: 10px;
}}

.modal-done p {{
  font-size: 0.98rem;
  margin-bottom: 24px;
}}

/* ==========================================================================
   PHOTO LIGHTBOX MODAL
   ========================================================================== */
.lightbox-overlay {{
  position: fixed;
  inset: 0;
  z-index: 10000;
  background: rgba(3, 14, 11, 0.92);
  backdrop-filter: blur(12px);
  display: none;
  place-items: center;
  padding: 24px;
}}

.lightbox-overlay.active {{
  display: grid;
}}

.lightbox-content {{
  position: relative;
  max-width: 900px;
  max-height: 88vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  animation: modalScale 0.25s ease-out;
}}

.lightbox-img-wrapper {{
  max-height: 72vh;
  display: flex;
  justify-content: center;
  align-items: center;
}}

.lightbox-img-wrapper img {{
  max-height: 72vh;
  max-width: 100%;
  object-fit: contain;
  border-radius: 12px;
  box-shadow: 0 10px 40px rgba(0,0,0,0.5);
}}

.lightbox-caption {{
  margin-top: 14px;
  text-align: center;
  color: #FFFFFF;
}}

.lightbox-caption h4 {{
  font-size: 1.15rem;
  color: #FFFFFF;
  margin-bottom: 4px;
}}

.lightbox-caption p {{
  font-size: 0.88rem;
  color: #A3C9BD;
}}

.lightbox-close {{
  position: absolute;
  top: -46px;
  right: 0;
  color: #FFFFFF;
  font-size: 1.8rem;
  background: none;
  cursor: pointer;
}}

.lightbox-nav {{
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  color: #FFFFFF;
  display: grid;
  place-items: center;
  font-size: 1.5rem;
  cursor: pointer;
  transition: background 0.2s ease;
}}

.lightbox-nav:hover {{
  background: rgba(255, 255, 255, 0.4);
}}

.lightbox-prev {{ left: -60px; }}
.lightbox-next {{ right: -60px; }}

@media (max-width: 900px) {{
  .lightbox-prev {{ left: 10px; top: 92%; }}
  .lightbox-next {{ right: 10px; top: 92%; }}
}}

/* ==========================================================================
   FLOATING ACTION BUTTONS
   ========================================================================== */
.fab-container {{
  position: fixed;
  bottom: 24px;
  right: 24px;
  z-index: 800;
  display: flex;
  flex-direction: column;
  gap: 12px;
  align-items: flex-end;
}}

.fab-whatsapp {{
  width: 58px;
  height: 58px;
  border-radius: 50%;
  background: #25D366;
  color: #FFFFFF;
  display: grid;
  place-items: center;
  font-size: 1.8rem;
  box-shadow: 0 8px 24px rgba(37, 211, 102, 0.45);
  animation: pulseFab 2.8s infinite;
  transition: transform 0.2s ease;
}}

.fab-whatsapp:hover {{
  transform: scale(1.1);
}}

.fab-quick-consult {{
  display: flex;
  align-items: center;
  gap: 8px;
  background: linear-gradient(135deg, var(--brand-gold), #DE9221);
  color: #211500;
  font-weight: 700;
  font-size: 0.88rem;
  padding: 10px 18px;
  border-radius: var(--radius-full);
  box-shadow: 0 6px 20px rgba(242, 169, 59, 0.45);
  cursor: pointer;
  transition: transform 0.2s ease;
}}

.fab-quick-consult:hover {{
  transform: translateY(-2px);
}}

/* Auto popup notification toast */
.auto-popup-toast {{
  position: fixed;
  bottom: 96px;
  left: 24px;
  z-index: 750;
  background: var(--bg-card);
  border: 1.5px solid var(--border-subtle);
  border-radius: var(--radius-md);
  padding: 14px 18px;
  box-shadow: var(--shadow-lg);
  max-width: 320px;
  display: none;
  animation: slideToast 0.4s ease-out;
}}

.auto-popup-toast.active {{
  display: flex;
  align-items: center;
  gap: 12px;
}}

/* ==========================================================================
   ANIMATION KEYFRAMES
   ========================================================================== */
@keyframes logoBreath {{
  0%, 100% {{ transform: scale(1); }}
  50% {{ transform: scale(1.05); }}
}}

@keyframes rotateSpin {{
  from {{ transform: rotate(0deg); }}
  to {{ transform: rotate(360deg); }}
}}

@keyframes floatBadge {{
  0%, 100% {{ transform: translateY(0); }}
  50% {{ transform: translateY(-7px); }}
}}

@keyframes pulseDot {{
  0% {{ box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.5); }}
  70% {{ box-shadow: 0 0 0 9px rgba(16, 185, 129, 0); }}
  100% {{ box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }}
}}

@keyframes pulseFab {{
  0% {{ box-shadow: 0 0 0 0 rgba(37, 211, 102, 0.6); }}
  70% {{ box-shadow: 0 0 0 16px rgba(37, 211, 102, 0); }}
  100% {{ box-shadow: 0 0 0 0 rgba(37, 211, 102, 0); }}
}}

@keyframes marqueeScroll {{
  from {{ transform: translateX(0); }}
  to {{ transform: translateX(-50%); }}
}}

@keyframes modalScale {{
  from {{ opacity: 0; transform: scale(0.92); }}
  to {{ opacity: 1; transform: scale(1); }}
}}

@keyframes slideToast {{
  from {{ opacity: 0; transform: translateY(20px); }}
  to {{ opacity: 1; transform: translateY(0); }}
}}

/* Scroll reveal helper */
.reveal {{
  opacity: 0;
  transform: translateY(24px);
  transition: opacity 0.6s cubic-bezier(0.16, 1, 0.3, 1), transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
}}

.reveal.visible {{
  opacity: 1;
  transform: translateY(0);
}}

@media (prefers-reduced-motion: reduce) {{
  *, *::before, *::after {{
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }}
}}
</style>
</head>
<body>

<!-- Top Announcement Banner -->
<div class="top-bar">
  <span class="pill-badge">🌿 14 YEARS OF TRUST</span>
  <span>SWASTH PARIVAR COMMUNITY · ONLINE GLOBALLY ON ZOOM &amp; GANDHINAGAR, KOLHAPUR</span>
  <span class="pill-badge">FREE FIRST CONSULTATION</span>
</div>

<!-- Header Navigation -->
<header>
  <div class="wrap">
    <nav>
      <a href="#top" class="brand">
        <div class="logo-orb">
          <img src="logo/logo-transparent.png" alt="Swasth Parivar Community Logo">
        </div>
        <div class="brand-text">
          <span class="brand-name">SANGITA WAGHELA</span>
          <span class="brand-tag">Sr. Expert Weight Loss Coach &amp; Lifestyle Coach</span>
        </div>
      </a>

      <div class="nav-links">
        <a href="#about">About Story</a>
        <a href="#programs">Programs</a>
        <a href="#reviews">Transformations (21+)</a>
        <a href="#coach-gallery">Coach Life ({len(ceo_data)})</a>
        <a href="#bmi-tool">BMI Tool</a>
        <a href="#faq">FAQ</a>
        <a href="#contact">Contact</a>
      </div>

      <div class="nav-actions">
        <button class="theme-toggle" id="themeToggle" aria-label="Toggle dark/light mode">◐</button>
        <button class="btn btn-primary" onclick="openConsultationModal()">Book Free Call</button>
        <button class="menu-toggle" id="menuToggle" aria-label="Toggle navigation menu">☰</button>
      </div>
    </nav>
  </div>
</header>

<!-- Mobile Navigation Drawer -->
<div class="mobile-drawer" id="mobileDrawer">
  <a href="#about" onclick="closeDrawer()">About Story</a>
  <a href="#programs" onclick="closeDrawer()">Coaching Programs</a>
  <a href="#reviews" onclick="closeDrawer()">Client Transformations (21)</a>
  <a href="#coach-gallery" onclick="closeDrawer()">Coach Life & Awards ({len(ceo_data)})</a>
  <a href="#bmi-tool" onclick="closeDrawer()">Quick BMI Check</a>
  <a href="#faq" onclick="closeDrawer()">Frequently Asked Questions</a>
  <a href="#contact" onclick="closeDrawer()">Get in Touch</a>
  <button class="btn btn-primary" style="margin-top:14px;width:100%" onclick="closeDrawer();openConsultationModal()">Book Free Consultation</button>
</div>

<main id="top">

  <!-- HERO SECTION -->
  <section class="hero">
    <div class="wrap">
      <div class="hero-grid">
        <div class="hero-content">
          <div class="status-pill">
            <span class="status-dot"></span>
            <span>Online Globally on Zoom &amp; Health Centre, Gandhinagar, Kolhapur</span>
          </div>

          <h1>Transform Your Health & Energy with <span class="gradient-text">Sustainable Habits</span></h1>
          
          <p class="hero-lead">
            I’m <b>SANGITA WAGHELA</b> — Sr. Expert Weight Loss Coach &amp; Lifestyle Coach. For over 14 years, I've empowered busy individuals and families at our Health Centre in Gandhinagar, Kolhapur and globally on Zoom to lose weight, correct hormonal balance, and unlock energetic vitality — using simple Indian home foods without starvation.
          </p>

          <div class="hero-bullets">
            <div class="bullet-item"><span class="bullet-icon">✓</span> 100% Home-Cooked Food Meal Plans (No Crash Dieting)</div>
            <div class="bullet-item"><span class="bullet-icon">✓</span> Daily WhatsApp Accountability & Weekly Inch-Loss Reviews</div>
            <div class="bullet-item"><span class="bullet-icon">✓</span> Support for PCOS, Thyroid, Energy & Metabolic Health</div>
          </div>

          <div class="hero-ctas">
            <button class="btn btn-primary" onclick="openConsultationModal()">✨ Book Free Consultation</button>
            <a class="btn btn-outline" href="#reviews">🏆 See 21+ Transformations</a>
            <a class="btn btn-whatsapp" id="heroWhatsApp" target="_blank" rel="noopener">💬 WhatsApp Direct</a>
          </div>

          <div class="hero-stats">
            <div class="stat-item"><b>14+</b><span>Years of Trust</span></div>
            <div class="stat-item"><b>500+</b><span>Lives Transformed</span></div>
            <div class="stat-item"><b>100%</b><span>Personalized Food</span></div>
            <div class="stat-item"><b>5.0 ★</b><span>Client Rating</span></div>
          </div>
        </div>

        <!-- Hero Visual Spotlight -->
        <div class="hero-visual">
          <div class="visual-backdrop"></div>
          
          <div class="coach-card-spotlight">
            <div class="coach-img-wrapper">
              <img src="ceo/WhatsApp%20Image%202026-11-28%20at%202.54.28%20PM.jpeg" alt="Coach Sangeeta & Hiralal Waghela">
            </div>

            <!-- Floating Micro-Badges -->
            <div class="float-badge badge-top">
              <div class="badge-icon-box">🏆</div>
              <div>14 Years of Trust</div>
            </div>

            <div class="float-badge badge-mid">
              <div class="badge-icon-box">🔥</div>
              <div>16kg Self-Transformation</div>
            </div>

            <div class="float-badge badge-bottom">
              <div class="badge-icon-box">⭐</div>
              <div>500+ Happy Families</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- MARQUEE TRUST STRIP -->
  <div class="marquee-strip">
    <div class="marquee-track">
      <div class="marquee-item"><span class="marquee-dot"></span> SWASTH PARIVAR COMMUNITY</div>
      <div class="marquee-item"><span class="marquee-dot"></span> 100% HOME-COOKED INDIAN MEAL PLANS</div>
      <div class="marquee-item"><span class="marquee-dot"></span> SUSTAINABLE FAT LOSS & INCH LOSS</div>
      <div class="marquee-item"><span class="marquee-dot"></span> WOMEN'S HORMONAL WELLNESS (PCOS / THYROID)</div>
      <div class="marquee-item"><span class="marquee-dot"></span> 14 YEARS OF TRUST &amp; COMMUNITY HONORS</div>
      <div class="marquee-item"><span class="marquee-dot"></span> DAILY WHATSAPP ACCOUNTABILITY</div>
      <div class="marquee-item"><span class="marquee-dot"></span> ONLINE GLOBALLY ON ZOOM &amp; HEALTH CENTRE GANDHINAGAR, KOLHAPUR</div>
      <!-- duplicate for seamless loop -->
      <div class="marquee-item"><span class="marquee-dot"></span> SWASTH PARIVAR COMMUNITY</div>
      <div class="marquee-item"><span class="marquee-dot"></span> 100% HOME-COOKED INDIAN MEAL PLANS</div>
      <div class="marquee-item"><span class="marquee-dot"></span> SUSTAINABLE FAT LOSS & INCH LOSS</div>
      <div class="marquee-item"><span class="marquee-dot"></span> WOMEN'S HORMONAL WELLNESS (PCOS / THYROID)</div>
      <div class="marquee-item"><span class="marquee-dot"></span> 14 YEARS OF TRUST &amp; COMMUNITY HONORS</div>
      <div class="marquee-item"><span class="marquee-dot"></span> DAILY WHATSAPP ACCOUNTABILITY</div>
      <div class="marquee-item"><span class="marquee-dot"></span> ONLINE GLOBALLY ON ZOOM &amp; HEALTH CENTRE GANDHINAGAR, KOLHAPUR</div>
    </div>
  </div>

  <!-- ABOUT & PERSONAL TRANSFORMATION SECTION -->
  <section id="about" class="section-padding">
    <div class="wrap">
      <div class="about-grid">
        <div class="about-dual-photos">
          <div class="photo-card" onclick="openSingleLightbox('rev/WhatsApp%20Image%202026-11-28%20at%202.54.24%20PM%20%283%29.jpeg', 'Coach Sangeeta\'s Personal Transformation', 'Sangeeta lost 16 kg herself before guiding hundreds of others across Kolhapur.')">
            <div class="photo-card-img">
              <img src="rev/WhatsApp%20Image%202026-11-28%20at%202.54.24%20PM%20%283%29.jpeg" alt="Coach Sangeeta Before and After">
            </div>
            <div class="photo-card-label">
              <b>My Personal Journey</b>
              <span>Before & After Transformation</span>
            </div>
          </div>

          <div class="photo-card" onclick="openSingleLightbox('ceo/WhatsApp%20Image%202026-11-28%20at%203.02.43%20PM.jpeg', '12-Year Community Excellence Award', 'Recognized for 12 continuous years of inspiring health and wellness in Swasth Parivar.')">
            <div class="photo-card-img">
              <img src="ceo/WhatsApp%20Image%202026-11-28%20at%203.02.43%20PM.jpeg" alt="Sangeeta Waghela 12 Year Award">
            </div>
            <div class="photo-card-label">
              <b>12-Year Trophy Milestone</b>
              <span>Official Community Honors</span>
            </div>
          </div>
        </div>

        <div class="about-text">
          <span class="section-tag">MEET YOUR COACH</span>
          <h2>"I Walked the Talk. Before Helping Others, I Transformed Myself."</h2>
          
          <p>
            Hi, I’m <b>SANGITA WAGHELA</b> — Sr. Expert Weight Loss Coach &amp; Lifestyle Coach. I didn't learn wellness from textbooks alone — I lived it. Years ago, I struggled with stubborn post-family weight gain, fatigue, and low vitality. I tried extreme restrictions, only to regain the weight.
          </p>
          <p>
            Everything changed when I adopted the principles of balanced daily nutrition, simple kitchen meals, mindful hydration, and daily accountability. I lost 16 kg, restored my glowing health, and found a lifelong passion.
          </p>
          <p>
            Through the <b>Swasth Parivar Community</b>, my mission for the past 14 years has been simple: walk hand-in-hand with you, celebrate every small win, and build habits that fit your actual life.
          </p>

          <div class="pillars-grid">
            <div class="pillar-item">
              <span class="pillar-icon">🍲</span>
              <h4>Home Kitchen Foods</h4>
              <p>Roti, dal, sabzi, curd, and natural foods. No exotic or unaffordable diets.</p>
            </div>
            <div class="pillar-item">
              <span class="pillar-icon">🧘</span>
              <h4>Mindful Habits</h4>
              <p>Gentle movement, hydration, and deep restorative sleep hygiene.</p>
            </div>
            <div class="pillar-item">
              <span class="pillar-icon">📱</span>
              <h4>Daily Mentorship</h4>
              <p>Daily check-ins on WhatsApp so you are never left guessing what to eat.</p>
            </div>
            <div class="pillar-item">
              <span class="pillar-icon">🤝</span>
              <h4>Non-Judgemental</h4>
              <p>A caring, supportive coach who understands your family and work schedule.</p>
            </div>
          </div>

          <button class="btn btn-primary" onclick="openConsultationModal('Personal Wellness Coaching')">Talk to Sangeeta 1-on-1</button>
        </div>
      </div>
    </div>
  </section>

  <!-- COACHING PROGRAMS -->
  <section id="programs" class="section-padding section-alt">
    <div class="wrap">
      <div class="section-header">
        <span class="section-tag">CUSTOMIZED GUIDANCE</span>
        <h2>Programs Designed for Real Life</h2>
        <p>Every body is unique. Choose your goal below to book your tailored assessment call.</p>
      </div>

      <div class="programs-grid">
        <!-- Program 1 -->
        <div class="program-card">
          <div>
            <div class="program-header">
              <div class="program-icon">⚖️</div>
              <span class="program-duration">30 / 60 / 90 Days</span>
            </div>
            <h3>Sustainable Weight Management</h3>
            <p>Targeted fat loss and inch loss without muscle loss or starvation. Built around Indian cuisine.</p>
            <ul class="program-features">
              <li>Home food macro balancing</li>
              <li>Weekly inch and weight tracking</li>
              <li>Metabolic reset & craves control</li>
              <li>Daily WhatsApp food plate review</li>
            </ul>
          </div>
          <button class="btn btn-outline" onclick="openConsultationModal('Sustainable Weight Management')">Enquire for This Program</button>
        </div>

        <!-- Program 2 -->
        <div class="program-card">
          <div>
            <div class="program-header">
              <div class="program-icon">🌸</div>
              <span class="program-duration">Specialized</span>
            </div>
            <h3>Women's Hormonal Wellness</h3>
            <p>Personalized nutrition support for PCOS, PCOD, thyroid imbalances, menopause, and postpartum energy.</p>
            <ul class="program-features">
              <li>PCOS-friendly meal balancing</li>
              <li>Cycle-aligned nutrition tips</li>
              <li>Cortisol & stress reduction</li>
              <li>Natural vitality and hair/skin glow</li>
            </ul>
          </div>
          <button class="btn btn-outline" onclick="openConsultationModal('Women\'s Hormonal Wellness')">Enquire for This Program</button>
        </div>

        <!-- Program 3 -->
        <div class="program-card">
          <div>
            <div class="program-header">
              <div class="program-icon">🥗</div>
              <span class="program-duration">Custom Blueprint</span>
            </div>
            <h3>Nutrition & Home Diet Plans</h3>
            <p>Clear, easy meal guides for working professionals and homemakers using local groceries.</p>
            <ul class="program-features">
              <li>Tailored daily meal structures</li>
              <li>Healthy snack & tea alternatives</li>
              <li>Dining out & festival food strategy</li>
              <li>Budget and family-friendly ingredients</li>
            </ul>
          </div>
          <button class="btn btn-outline" onclick="openConsultationModal('Nutrition & Home Diet Plans')">Enquire for This Program</button>
        </div>

        <!-- Program 4 -->
        <div class="program-card">
          <div>
            <div class="program-header">
              <div class="program-icon">🌙</div>
              <span class="program-duration">Mind & Body</span>
            </div>
            <h3>Stress Relief & Deep Sleep</h3>
            <p>Techniques and routines to calm your nervous system, sleep deeply, and wake up refreshed.</p>
            <ul class="program-features">
              <li>Evening wind-down rituals</li>
              <li>Simple breathwork & hydration rules</li>
              <li>Low-energy & burnout recovery</li>
              <li>Restorative mindset coaching</li>
            </ul>
          </div>
          <button class="btn btn-outline" onclick="openConsultationModal('Stress Relief & Deep Sleep')">Enquire for This Program</button>
        </div>

        <!-- Program 5 -->
        <div class="program-card">
          <div>
            <div class="program-header">
              <div class="program-icon">👨‍👩‍👧</div>
              <span class="program-duration">All Ages</span>
            </div>
            <h3>Whole Family Wellness</h3>
            <p>Build healthy nutrition habits for kids, teenagers, parents, and grandparents together.</p>
            <ul class="program-features">
              <li>Nutritious family meals</li>
              <li>Kid-friendly wholesome recipes</li>
              <li>Joint mobility & energy for elders</li>
              <li>Shared family health goals</li>
            </ul>
          </div>
          <button class="btn btn-outline" onclick="openConsultationModal('Whole Family Wellness')">Enquire for This Program</button>
        </div>

        <!-- Program 6 -->
        <div class="program-card">
          <div>
            <div class="program-header">
              <div class="program-icon">⚡</div>
              <span class="program-duration">Active Life</span>
            </div>
            <h3>Fitness & Daily Stamina</h3>
            <p>Gentle movement, yoga stretches, and daily walking routines to keep your metabolism active.</p>
            <ul class="program-features">
              <li>No gym required — home friendly</li>
              <li>Posture & joint flexibility</li>
              <li>All-day sustained work energy</li>
              <li>Weekly progression check</li>
            </ul>
          </div>
          <button class="btn btn-outline" onclick="openConsultationModal('Fitness & Daily Stamina')">Enquire for This Program</button>
        </div>
      </div>
    </div>
  </section>

  <!-- CLIENT TRANSFORMATIONS & REVIEWS (rev/ photos) -->
  <section id="reviews" class="section-padding">
    <div class="wrap">
      <div class="section-header">
        <span class="section-tag">REAL CLIENTS · REAL PROOF</span>
        <h2>Client Transformations & Reviews</h2>
        <p>Browse 21 authentic Before & After transformations and milestone moments. Tap any photo to view in high resolution.</p>
      </div>

      <div class="gallery-controls">
        <button class="filter-btn active" data-filter="all" onclick="filterGallery('all', this)">All Results (21)</button>
        <button class="filter-btn" data-filter="weightloss" onclick="filterGallery('weightloss', this)">Weight Loss</button>
        <button class="filter-btn" data-filter="women" onclick="filterGallery('women', this)">Women's Wellness</button>
        <button class="filter-btn" data-filter="family" onclick="filterGallery('family', this)">Couples & Family</button>
        <button class="filter-btn" data-filter="seminar" onclick="filterGallery('seminar', this)">Community</button>
      </div>

      <div class="gallery-grid" id="reviewsGrid">
        <!-- Dynamically injected via JavaScript with all 21 photos -->
      </div>
    </div>
  </section>

  <!-- COACH LIFE & COMMUNITY IMPACT (ceo/ photos) -->
  <section id="coach-gallery" class="section-padding section-alt">
    <div class="wrap">
      <div class="section-header">
        <span class="section-tag">COACH IN ACTION</span>
        <h2>14 Years of Community, Awards &amp; Seminars</h2>
        <p>Explore {len(ceo_data)} highlights of Coach Sangita guiding health camps, mega seminars with hundreds of attendees, and receiving honors.</p>
      </div>

      <div class="gallery-controls">
        <button class="filter-btn active" data-coach-filter="all" onclick="filterCoachGallery('all', this)">All Highlights ({len(ceo_data)})</button>
        <button class="filter-btn" data-coach-filter="awards" onclick="filterCoachGallery('awards', this)">Awards & Trophies</button>
        <button class="filter-btn" data-coach-filter="leadership" onclick="filterCoachGallery('leadership', this)">Leadership</button>
        <button class="filter-btn" data-coach-filter="workshops" onclick="filterCoachGallery('workshops', this)">Workshops & Camps</button>
        <button class="filter-btn" data-coach-filter="community" onclick="filterCoachGallery('community', this)">Community</button>
      </div>

      <div class="coach-gallery-grid" id="coachGrid">
        <!-- Dynamically injected via JavaScript with 38 CEO photos -->
      </div>
    </div>
  </section>

  <!-- INTERACTIVE BMI & WELLNESS CALCULATOR -->
  <section id="bmi-tool" class="section-padding">
    <div class="wrap">
      <div class="section-header">
        <span class="section-tag">INSTANT HEALTH CHECK</span>
        <h2>Interactive BMI & Habit Calculator</h2>
        <p>Adjust your height and weight to instantly discover your body mass index, healthy range, and hydration target.</p>
      </div>

      <div class="bmi-container">
        <div class="bmi-inputs">
          <div class="input-group">
            <div class="input-label-row">
              <label for="heightRange">Your Height (cm)</label>
              <span class="slider-val" id="heightVal">162 cm</span>
            </div>
            <input type="range" id="heightRange" min="120" max="210" value="162" oninput="updateBMI()">
          </div>

          <div class="input-group">
            <div class="input-label-row">
              <label for="weightRange">Your Weight (kg)</label>
              <span class="slider-val" id="weightVal">68 kg</span>
            </div>
            <input type="range" id="weightRange" min="35" max="150" value="68" oninput="updateBMI()">
          </div>

          <div class="input-group">
            <div class="input-label-row">
              <label for="ageInput">Your Age</label>
              <span class="slider-val" id="ageVal">35 yrs</span>
            </div>
            <input type="range" id="ageInput" min="12" max="80" value="35" oninput="updateBMI()">
          </div>
        </div>

        <div class="bmi-result-card">
          <div class="bmi-number" id="bmiDisplay">25.9</div>
          <div class="bmi-category-badge" id="bmiBadge">Overweight Range</div>
          <p class="bmi-insights" id="bmiNote">You are approximately 8-10 kg above your optimal healthy weight range.</p>

          <div class="bmi-stats-pills">
            <div class="bmi-stat-pill">
              <span>Ideal Weight:</span>
              <b id="idealWeightDisplay">52 - 62 kg</b>
            </div>
            <div class="bmi-stat-pill">
              <span>Daily Water Goal:</span>
              <b id="waterGoalDisplay">2.7 - 3.2 Liters</b>
            </div>
          </div>

          <button class="btn btn-primary" onclick="openModalWithBMI()">Get Custom Diet Plan for My BMI</button>
        </div>
      </div>
    </div>
  </section>

  <!-- HOW IT WORKS -->
  <section class="section-padding section-alt">
    <div class="wrap">
      <div class="section-header">
        <span class="section-tag">SIMPLE ROADMAP</span>
        <h2>How Coaching Works With Sangeeta</h2>
        <p>Four friendly steps to start feeling lighter, calmer, and more energized.</p>
      </div>

      <div class="steps-grid">
        <div class="step-card">
          <div class="step-number">1</div>
          <h3>Share Your Details</h3>
          <p>Fill out our short consultation form. It takes less than 60 seconds.</p>
        </div>

        <div class="step-card">
          <div class="step-number">2</div>
          <h3>Free 1-on-1 Call</h3>
          <p>We connect on WhatsApp or phone to understand your lifestyle, routine, and challenges.</p>
        </div>

        <div class="step-card">
          <div class="step-number">3</div>
          <h3>Your Custom Plan</h3>
          <p>Receive your personalized food plate guidelines, hydration goals, and gentle daily habits.</p>
        </div>

        <div class="step-card">
          <div class="step-number">4</div>
          <h3>Daily WhatsApp Support</h3>
          <p>Daily check-ins, recipe ideas, motivation, and weekly inch loss reviews to ensure results.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- FAQ SECTION -->
  <section id="faq" class="section-padding">
    <div class="wrap">
      <div class="section-header">
        <span class="section-tag">COMMON QUESTIONS</span>
        <h2>Frequently Asked Questions</h2>
        <p>Everything you need to know about working with Sangeeta Waghela.</p>
      </div>

      <div class="faq-list">
        <div class="faq-item active">
          <button class="faq-question" onclick="toggleFaq(this)">
            <span>Is the initial consultation call really free?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-answer">
            Yes, 100% free! We have an informal 15-minute conversation on WhatsApp or phone. We discuss your current routine, health history, and realistic targets. Sangeeta will give you honest feedback on how she can guide you.
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-question" onclick="toggleFaq(this)">
            <span>Can I join from outside Kolhapur?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-answer">
            Absolutely! We provide <b>Online service globally on Zoom</b> so you can join from Pune, Mumbai, Bangalore, anywhere in India, or worldwide. For offline guidance, you can visit us at our <b>Health Centre, Gandhinagar, Kolhapur, Maharashtra</b>.
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-question" onclick="toggleFaq(this)">
            <span>Do I have to stop eating roti, rice or sweets completely?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-answer">
            Not at all! We never recommend crash dieting. The plan is built entirely on normal Indian kitchen meals: roti, sabzi, dal, rice, salad, curd, and seasonal fruits. You learn portion control, nutrient balancing, and timing that lets you enjoy family meals without guilt.
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-question" onclick="toggleFaq(this)">
            <span>Do I need to go to a gym or do heavy workouts?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-answer">
            No gym membership is needed! 80% of fat loss and health restoration is nutrition and lifestyle habits. We focus on gentle daily movement, walking steps, and home stretches that fit naturally into your busy day.
          </div>
        </div>

        <div class="faq-item">
          <button class="faq-question" onclick="toggleFaq(this)">
            <span>How soon can I expect visible results?</span>
            <span class="faq-icon">+</span>
          </button>
          <div class="faq-answer">
            Most clients report significantly improved digestion, deeper sleep, and lighter morning energy within the first 7 to 10 days! Noticeable fat loss and inch reduction are typically measured at each weekly check-in.
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- CONTACT SECTION -->
  <section id="contact" class="section-padding section-alt">
    <div class="wrap">
      <div class="section-header">
        <span class="section-tag">OUR SERVICE &amp; DIRECT CONNECT</span>
        <h2>Let’s Start Your Journey Today</h2>
        <p><b>Online Service:</b> Globally on Zoom &nbsp;·&nbsp; <b>Offline Service:</b> Visit at Health Centre, Gandhinagar, Kolhapur, Maharashtra.</p>
      </div>

      <div class="contact-grid" style="margin-bottom:24px">
        <div class="contact-card">
          <div class="contact-icon">🌐</div>
          <b>Online Service (Global)</b>
          <p>Live 1-on-1 &amp; community coaching globally on Zoom</p>
        </div>

        <a class="contact-card" href="https://maps.google.com/?q=Gandhinagar+Kolhapur+Maharashtra" target="_blank" rel="noopener">
          <div class="contact-icon">🏥</div>
          <b>Offline Service (Visit Centre)</b>
          <p>Health Centre, Gandhinagar, Kolhapur, Maharashtra</p>
        </a>
      </div>

      <div class="contact-grid">
        <a class="contact-card" href="tel:+917030240606">
          <div class="contact-icon">📞</div>
          <b>Call Sangita Directly</b>
          <p>+91 7030240606</p>
        </a>

        <a class="contact-card" href="tel:+919046453636">
          <div class="contact-icon">📱</div>
          <b>Alternate Line</b>
          <p>+91 9046453636</p>
        </a>

        <a class="contact-card" id="contactWhatsApp" target="_blank" rel="noopener">
          <div class="contact-icon">💬</div>
          <b>Chat on WhatsApp</b>
          <p>Instant reply & guidance</p>
        </a>

        <a class="contact-card" href="mailto:Sangitawaghela1982@gmail.com">
          <div class="contact-icon">✉️</div>
          <b>Email Us</b>
          <p>Sangitawaghela1982@gmail.com</p>
        </a>
      </div>

      <div class="contact-grid" style="margin-top:24px">
        <a class="contact-card" href="https://www.instagram.com/sangita_hiralal24/" target="_blank" rel="noopener me">
          <div class="contact-icon">📸</div>
          <b>Instagram</b>
          <p>@sangita_hiralal24</p>
        </a>

        <a class="contact-card" href="https://www.facebook.com/share/1KEJ29fpmS/?mibextid=wwXIfr" target="_blank" rel="noopener me">
          <div class="contact-icon">📘</div>
          <b>Facebook</b>
          <p>Sangita Waghela Official</p>
        </a>

        <a class="contact-card" href="https://in.linkedin.com/in/sangeeta-waghela-1a85b8201" target="_blank" rel="noopener me">
          <div class="contact-icon">💼</div>
          <b>LinkedIn</b>
          <p>Sangeeta Waghela Profile</p>
        </a>

        <a class="contact-card" href="https://share.google/qHVsWtoMfkPBJgOw0" target="_blank" rel="noopener me">
          <div class="contact-icon">📍</div>
          <b>Google Profile</b>
          <p>View &amp; Review on Google</p>
        </a>
      </div>

      <div style="text-align:center">
        <button class="btn btn-primary" onclick="openConsultationModal()">Open Free Consultation Form</button>
      </div>
    </div>
  </section>

</main>

<!-- FOOTER -->
<footer>
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <h3>SANGITA WAGHELA</h3>
        <p>Sr. Expert Weight Loss Coach &amp; Lifestyle Coach · Swasth Parivar Community. Helping you achieve lifelong healthy weight, hormonal harmony, and vibrant vitality through sustainable habits.</p>
        <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:16px">
          <a href="https://www.instagram.com/sangita_hiralal24/" target="_blank" rel="noopener me" style="color:#FFD485;font-weight:700;font-size:0.88rem">Instagram</a>
          <a href="https://www.facebook.com/share/1KEJ29fpmS/?mibextid=wwXIfr" target="_blank" rel="noopener me" style="color:#FFD485;font-weight:700;font-size:0.88rem">Facebook</a>
          <a href="https://in.linkedin.com/in/sangeeta-waghela-1a85b8201" target="_blank" rel="noopener me" style="color:#FFD485;font-weight:700;font-size:0.88rem">LinkedIn</a>
          <a href="https://share.google/qHVsWtoMfkPBJgOw0" target="_blank" rel="noopener me" style="color:#FFD485;font-weight:700;font-size:0.88rem">Google Profile</a>
        </div>
      </div>

      <div class="footer-links">
        <h4>Navigation</h4>
        <ul>
          <li><a href="#about">About Coach Sangeeta</a></li>
          <li><a href="#programs">Coaching Programs</a></li>
          <li><a href="#reviews">Transformations Gallery (21)</a></li>
          <li><a href="#coach-gallery">Community Moments ({len(ceo_data)})</a></li>
          <li><a href="#bmi-tool">BMI & Health Tool</a></li>
        </ul>
      </div>

      <div class="footer-links">
        <h4>Our Service &amp; Centre</h4>
        <ul>
          <li>Online Service: Globally on Zoom</li>
          <li>Offline Service: Health Centre, Gandhinagar, Kolhapur, Maharashtra</li>
          <li>Phone: +91 7030240606</li>
          <li>Email: Sangitawaghela1982@gmail.com</li>
        </ul>
      </div>
    </div>

    <div class="footer-bottom">
      © 2026 SANGITA HIRALAL WAGHELA · Swasth Parivar Community · 14 Years of Trust · All Rights Reserved.<br>
      Disclaimer: Wellness coaching results vary from person to person. Guidance is for lifestyle improvement and is not a substitute for clinical medical treatment.
    </div>
  </div>
</footer>

<!-- FLOATING ACTION BUTTONS -->
<div class="fab-container">
  <div class="fab-quick-consult" onclick="openConsultationModal()">
    <span>⚡ Free Consultation</span>
  </div>
  <a class="fab-whatsapp" id="fabWhatsApp" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
    💬
  </a>
</div>

<!-- AUTO-POPUP NOTIFICATION TOAST -->
<div class="auto-popup-toast" id="autoPopupToast">
  <div style="font-size:1.6rem">🌿</div>
  <div style="flex:1">
    <b style="font-size:0.9rem;display:block">Want a free diet review?</b>
    <span style="font-size:0.8rem;color:var(--text-muted)">Chat with Sangeeta for 15 mins.</span>
  </div>
  <button class="btn btn-primary" style="padding:6px 12px;font-size:0.8rem" onclick="openConsultationModal();dismissToast()">Yes</button>
  <button style="color:var(--text-muted);font-size:1rem;margin-left:4px" onclick="dismissToast()">✕</button>
</div>

<!-- POP-UP CONSULTATION MODAL -->
<div class="modal-overlay" id="consultationModal" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
  <div class="modal-window">
    <div class="modal-header">
      <div class="modal-coach-badge">
        <div class="modal-coach-avatar">
          <img src="logo/logo-transparent.png" alt="Sangeeta Waghela">
        </div>
        <div>
          <b style="font-size:0.98rem;display:block">SANGITA WAGHELA</b>
          <span style="font-size:0.74rem;color:var(--brand-primary);font-weight:700">Sr. Expert Weight Loss Coach &amp; Lifestyle Coach</span>
        </div>
      </div>
      <button class="modal-close-btn" onclick="closeConsultationModal()" aria-label="Close modal">✕</button>
    </div>

    <div class="modal-body">
      <!-- Form state -->
      <div id="modalFormContainer">
        <div class="modal-intro">
          <h3 id="modalTitle">Book Your Free Consultation</h3>
          <p>Select your goal and fill in your details. We will connect with you on WhatsApp with personalized guidance.</p>
        </div>

        <!-- Quick Goal Selection Chips -->
        <label style="font-size:0.88rem;font-weight:700;display:block;margin-bottom:8px">Quick Select Your Primary Goal:</label>
        <div class="goal-chips" id="goalChips">
          <button type="button" class="goal-chip" onclick="selectChip(this, 'Weight Loss (5-10 kg)')">⚖️ Lose 5-10 kg</button>
          <button type="button" class="goal-chip" onclick="selectChip(this, 'Weight Loss (10-20+ kg)')">🔥 Lose 10-20+ kg</button>
          <button type="button" class="goal-chip" onclick="selectChip(this, 'Women\'s Wellness / PCOS')">🌸 Women's Health / PCOS</button>
          <button type="button" class="goal-chip" onclick="selectChip(this, 'Healthy Home Diet Plan')">🥗 Home Meal Plan</button>
          <button type="button" class="goal-chip" onclick="selectChip(this, 'Family Nutrition')">👨‍👩‍👧 Family Wellness</button>
          <button type="button" class="goal-chip" onclick="selectChip(this, 'Energy & Vitality')">⚡ Boost Energy</button>
        </div>

        <form id="consultForm" novalidate onsubmit="handleFormSubmit(event)">
          <div class="form-grid">
            <div class="form-row">
              <div class="form-field" id="field-name">
                <label for="userName">Full Name *</label>
                <input type="text" id="userName" placeholder="e.g. Rahul Patil" required>
                <span class="field-error">Please enter your full name.</span>
              </div>

              <div class="form-field" id="field-phone">
                <label for="userPhone">WhatsApp Number *</label>
                <input type="tel" id="userPhone" placeholder="10-digit mobile number" maxlength="10" required>
                <span class="field-error">Please enter a valid 10-digit mobile number.</span>
              </div>
            </div>

            <div class="form-row">
              <div class="form-field">
                <label for="userAge">Age</label>
                <input type="number" id="userAge" placeholder="e.g. 34" min="10" max="95">
              </div>

              <div class="form-field">
                <label for="userCity">City</label>
                <input type="text" id="userCity" value="Kolhapur">
              </div>
            </div>

            <div class="form-field" id="field-program">
              <label for="userProgram">Interested Coaching Program *</label>
              <select id="userProgram" required>
                <option value="">Select a Program</option>
                <option value="Sustainable Weight Management">Sustainable Weight Management</option>
                <option value="Women's Hormonal Wellness">Women's Hormonal Wellness (PCOS/Thyroid)</option>
                <option value="Nutrition & Home Diet Plans">Nutrition & Home Diet Plans</option>
                <option value="Stress Relief & Deep Sleep">Stress Relief & Deep Sleep</option>
                <option value="Whole Family Wellness">Whole Family Wellness</option>
                <option value="Fitness & Daily Stamina">Fitness & Daily Stamina</option>
                <option value="Not Sure - Need Guidance">Not Sure Yet - Need General Guidance</option>
              </select>
              <span class="field-error">Please select a program.</span>
            </div>

            <div class="form-row">
              <div class="form-field">
                <label for="userMode">Our Service Mode</label>
                <select id="userMode">
                  <option value="Online Service (Globally on Zoom)">Online Service (Globally on Zoom)</option>
                  <option value="Offline Service (Health Centre, Gandhinagar, Kolhapur, Maharashtra)">Offline Service (Health Centre, Gandhinagar, Kolhapur, Maharashtra)</option>
                </select>
              </div>

              <div class="form-field">
                <label for="userTime">Best Time to Call</label>
                <select id="userTime">
                  <option value="Morning (9 AM - 12 PM)">Morning (9 AM - 12 PM)</option>
                  <option value="Afternoon (12 PM - 5 PM)">Afternoon (12 PM - 5 PM)</option>
                  <option value="Evening (5 PM - 8 PM)">Evening (5 PM - 8 PM)</option>
                </select>
              </div>
            </div>

            <div class="form-field">
              <label for="userGoalNotes">Tell Sangeeta about your health goals</label>
              <textarea id="userGoalNotes" rows="3" placeholder="e.g. I want to lose 10 kg, improve digestion, and feel energetic during work."></textarea>
            </div>

            <button type="submit" class="btn btn-primary submit-btn">
              💬 Book Free Consultation on WhatsApp
            </button>
          </div>
        </form>
      </div>

      <!-- Success state -->
      <div class="modal-done" id="modalDoneContainer">
        <div class="done-icon-badge">✓</div>
        <h3>You’re All Set!</h3>
        <p>Your details have been pre-formatted for WhatsApp. Click the button below if your WhatsApp did not open automatically.</p>
        <a class="btn btn-whatsapp" id="directWhatsAppLink" target="_blank" rel="noopener">Open WhatsApp with Sangeeta</a>
      </div>
    </div>
  </div>
</div>

<!-- PHOTO LIGHTBOX MODAL -->
<div class="lightbox-overlay" id="photoLightbox" role="dialog" aria-modal="true">
  <div class="lightbox-content">
    <button class="lightbox-close" onclick="closeLightbox()" aria-label="Close Lightbox">✕</button>
    <button class="lightbox-nav lightbox-prev" onclick="navigateLightbox(-1)" aria-label="Previous photo">‹</button>
    <button class="lightbox-nav lightbox-next" onclick="navigateLightbox(1)" aria-label="Next photo">›</button>

    <div class="lightbox-img-wrapper">
      <img id="lightboxImg" src="" alt="Enlarged view">
      <video id="lightboxVideo" controls playsinline style="display:none;max-height:72vh;max-width:100%;border-radius:12px;box-shadow:0 10px 40px rgba(0,0,0,0.5)"></video>
    </div>

    <div class="lightbox-caption">
      <h4 id="lightboxTitle">Photo Title</h4>
      <p id="lightboxDesc">Photo description and details.</p>
    </div>
  </div>
</div>

<!-- JAVASCRIPT LOGIC & PHOTO DATA -->
<script>
// Master Datasets
const REV_PHOTOS = {json.dumps(rev_data, ensure_ascii=False)};
const CEO_PHOTOS = {json.dumps(ceo_data, ensure_ascii=False)};

const WHATSAPP_NUM = "917030240606";

function buildWhatsAppUrl(msg) {{
  return "https://wa.me/" + WHATSAPP_NUM + "?text=" + encodeURIComponent(msg);
}}

// Setup Static WhatsApp Links
const defaultMsg = "Hello Sangeeta, I saw your wellness website and would like to book a free 1-on-1 health consultation.";
const defaultUrl = buildWhatsAppUrl(defaultMsg);

document.getElementById('heroWhatsApp').href = defaultUrl;
document.getElementById('fabWhatsApp').href = defaultUrl;
document.getElementById('contactWhatsApp').href = defaultUrl;

// Dark Mode Toggle
const themeToggle = document.getElementById('themeToggle');
themeToggle.onclick = function() {{
  const html = document.documentElement;
  const current = html.getAttribute('data-theme');
  const next = current === 'dark' ? 'light' : 'dark';
  html.setAttribute('data-theme', next);
  try {{ localStorage.setItem('theme', next); }} catch(e){{}}
}};

try {{
  const savedTheme = localStorage.getItem('theme');
  if (savedTheme) document.documentElement.setAttribute('data-theme', savedTheme);
}} catch(e){{}}

// Mobile Drawer Toggle
const menuToggle = document.getElementById('menuToggle');
const mobileDrawer = document.getElementById('mobileDrawer');

menuToggle.onclick = function() {{
  mobileDrawer.classList.toggle('active');
}};

function closeDrawer() {{
  mobileDrawer.classList.remove('active');
}}

// Render 21 Review Photos Grid
const reviewsGrid = document.getElementById('reviewsGrid');
function renderReviews(filter = 'all') {{
  reviewsGrid.innerHTML = '';
  REV_PHOTOS.forEach((item, index) => {{
    if (filter !== 'all' && item.category !== filter) return;

    const el = document.createElement('div');
    el.className = 'gallery-item';
    el.onclick = () => openLightboxByIndex('rev', index);
    el.innerHTML = `
      <div class="gallery-img-box">
        <span class="gallery-badge">${{item.tag}}</span>
        <img src="${{item.path}}" alt="${{item.title}}" loading="lazy">
        <div class="zoom-overlay"><div class="zoom-icon">🔍</div></div>
      </div>
      <div class="gallery-meta">
        <h4>${{item.title}}</h4>
        <p>${{item.desc}}</p>
        <div class="tag-row">
          <span style="color:var(--brand-accent)">Tap to view full resolution →</span>
        </div>
      </div>
    `;
    reviewsGrid.appendChild(el);
  }});
}}
renderReviews('all');

function filterGallery(cat, btn) {{
  document.querySelectorAll('#reviews .filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  renderReviews(cat);
}}

// Render CEO Photos & Videos Grid
const coachGrid = document.getElementById('coachGrid');
function renderCoachPhotos(filter = 'all') {{
  coachGrid.innerHTML = '';
  CEO_PHOTOS.forEach((item, index) => {{
    if (filter !== 'all' && item.category !== filter) return;

    const el = document.createElement('div');
    el.className = 'coach-item';
    el.onclick = () => openLightboxByIndex('ceo', index);
    const mediaHtml = item.type === 'video'
      ? `<video src="${{item.path}}" muted playsinline preload="metadata" style="width:100%;height:100%;object-fit:cover"></video>
         <div class="zoom-overlay" style="opacity:1;background:rgba(6,45,36,0.22)"><div class="zoom-icon">▶</div></div>`
      : `<img src="${{item.path}}" alt="${{item.title}}" loading="lazy">
         <div class="zoom-overlay"><div class="zoom-icon">🔍</div></div>`;
    el.innerHTML = `
      <div class="coach-img-box">
        ${{mediaHtml}}
      </div>
      <div class="coach-item-desc">
        <b>${{item.title}}</b>
        <span>${{item.tag}} · ${{item.desc}}</span>
      </div>
    `;
    coachGrid.appendChild(el);
  }});
}}
renderCoachPhotos('all');

function filterCoachGallery(cat, btn) {{
  document.querySelectorAll('#coach-gallery .filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  renderCoachPhotos(cat);
}}

// Lightbox Logic
let currentLightboxSource = [];
let currentLightboxIndex = 0;

function openLightboxByIndex(type, index) {{
  currentLightboxSource = type === 'rev' ? REV_PHOTOS : CEO_PHOTOS;
  currentLightboxIndex = index;
  updateLightboxContent();
  document.getElementById('photoLightbox').classList.add('active');
  document.body.style.overflow = 'hidden';
}}

function openSingleLightbox(src, title, desc) {{
  const imgEl = document.getElementById('lightboxImg');
  const vidEl = document.getElementById('lightboxVideo');
  vidEl.pause();
  vidEl.style.display = 'none';
  vidEl.src = '';
  imgEl.style.display = 'block';
  imgEl.src = src;
  document.getElementById('lightboxTitle').textContent = title;
  document.getElementById('lightboxDesc').textContent = desc;
  document.querySelector('.lightbox-prev').style.display = 'none';
  document.querySelector('.lightbox-next').style.display = 'none';
  document.getElementById('photoLightbox').classList.add('active');
  document.body.style.overflow = 'hidden';
}}

function updateLightboxContent() {{
  document.querySelector('.lightbox-prev').style.display = 'grid';
  document.querySelector('.lightbox-next').style.display = 'grid';
  const item = currentLightboxSource[currentLightboxIndex];
  if (!item) return;
  const imgEl = document.getElementById('lightboxImg');
  const vidEl = document.getElementById('lightboxVideo');
  if (item.type === 'video') {{
    imgEl.style.display = 'none';
    imgEl.src = '';
    vidEl.style.display = 'block';
    vidEl.src = item.path;
    vidEl.play().catch(() => {{}});
  }} else {{
    vidEl.pause();
    vidEl.style.display = 'none';
    vidEl.src = '';
    imgEl.style.display = 'block';
    imgEl.src = item.path;
  }}
  document.getElementById('lightboxTitle').textContent = item.title;
  document.getElementById('lightboxDesc').textContent = item.tag + ' — ' + item.desc;
}}

function navigateLightbox(dir) {{
  if (!currentLightboxSource.length) return;
  currentLightboxIndex = (currentLightboxIndex + dir + currentLightboxSource.length) % currentLightboxSource.length;
  updateLightboxContent();
}}

function closeLightbox() {{
  const vidEl = document.getElementById('lightboxVideo');
  vidEl.pause();
  vidEl.src = '';
  document.getElementById('photoLightbox').classList.remove('active');
  document.body.style.overflow = '';
}}

document.getElementById('photoLightbox').addEventListener('click', (e) => {{
  if (e.target.id === 'photoLightbox') closeLightbox();
}});

// FAQ Accordion Toggle
function toggleFaq(btn) {{
  const item = btn.closest('.faq-item');
  const wasActive = item.classList.contains('active');
  document.querySelectorAll('.faq-item').forEach(el => el.classList.remove('active'));
  if (!wasActive) {{
    item.classList.add('active');
  }}
}}

// Scroll Reveal Animations via IntersectionObserver
document.addEventListener('DOMContentLoaded', () => {{
  const observer = new IntersectionObserver((entries) => {{
    entries.forEach(entry => {{
      if (entry.isIntersecting) {{
        entry.target.classList.add('visible');
      }}
    }});
  }}, {{ threshold: 0.12 }});

  document.querySelectorAll('.gallery-item, .coach-item, .program-card, .step-card, .pillar-item, .photo-card, .section-header').forEach(el => {{
    el.classList.add('reveal');
    observer.observe(el);
  }});
}});

const modal = document.getElementById('consultationModal');
const modalFormContainer = document.getElementById('modalFormContainer');
const modalDoneContainer = document.getElementById('modalDoneContainer');

function openConsultationModal(programName) {{
  modalFormContainer.style.display = 'block';
  modalDoneContainer.style.display = 'none';
  if (programName) {{
    document.getElementById('userProgram').value = programName;
  }}
  modal.classList.add('active');
  document.body.style.overflow = 'hidden';
  setTimeout(() => document.getElementById('userName').focus(), 100);
}}

function closeConsultationModal() {{
  modal.classList.remove('active');
  document.body.style.overflow = '';
}}

modal.addEventListener('click', (e) => {{
  if (e.target.id === 'consultationModal') closeConsultationModal();
}});

document.addEventListener('keydown', (e) => {{
  if (e.key === 'Escape') {{
    closeConsultationModal();
    closeLightbox();
  }} else if (e.key === 'ArrowLeft') {{
    navigateLightbox(-1);
  }} else if (e.key === 'ArrowRight') {{
    navigateLightbox(1);
  }}
}});

// Goal Chip selection helper
function selectChip(btn, text) {{
  document.querySelectorAll('.goal-chip').forEach(c => c.classList.remove('selected'));
  btn.classList.add('selected');
  const notes = document.getElementById('userGoalNotes');
  if (!notes.value.includes(text)) {{
    notes.value = (notes.value ? notes.value + ' | ' : '') + 'Goal: ' + text;
  }}
  // Also try to match program dropdown
  if (text.includes('Weight Loss')) {{
    document.getElementById('userProgram').value = 'Sustainable Weight Management';
  }} else if (text.includes('PCOS') || text.includes('Women')) {{
    document.getElementById('userProgram').value = "Women's Hormonal Wellness";
  }} else if (text.includes('Diet Plan')) {{
    document.getElementById('userProgram').value = 'Nutrition & Home Diet Plans';
  }} else if (text.includes('Family')) {{
    document.getElementById('userProgram').value = 'Whole Family Wellness';
  }}
}}

// Form Validation & WhatsApp Submission
const phoneInput = document.getElementById('userPhone');
phoneInput.addEventListener('input', function() {{
  this.value = this.value.replace(/\\D/g, '');
}});

function handleFormSubmit(e) {{
  e.preventDefault();
  let isValid = true;

  const nameVal = document.getElementById('userName').value.trim();
  const phoneVal = document.getElementById('userPhone').value.trim();
  const progVal = document.getElementById('userProgram').value;
  const ageVal = document.getElementById('userAge').value || '-';
  const cityVal = document.getElementById('userCity').value || 'Kolhapur';
  const modeVal = document.getElementById('userMode').value;
  const timeVal = document.getElementById('userTime').value;
  const noteVal = document.getElementById('userGoalNotes').value.trim() || 'Please share initial guidance';

  // Validate Name
  const nameField = document.getElementById('field-name');
  if (nameVal.length < 2) {{
    nameField.classList.add('has-error');
    isValid = false;
  }} else {{
    nameField.classList.remove('has-error');
  }}

  // Validate Phone (10 digits starting 6-9)
  const phoneField = document.getElementById('field-phone');
  if (!/^[6-9]\\d{{9}}$/.test(phoneVal)) {{
    phoneField.classList.add('has-error');
    isValid = false;
  }} else {{
    phoneField.classList.remove('has-error');
  }}

  // Validate Program
  const progField = document.getElementById('field-program');
  if (!progVal) {{
    progField.classList.add('has-error');
    isValid = false;
  }} else {{
    progField.classList.remove('has-error');
  }}

  if (!isValid) return;

  // Format professional WhatsApp message
  const msg = 
    `🌟 *New Free Wellness Consultation Request*\\n\\n` +
    `👤 *Name:* ${{nameVal}}\\n` +
    `📱 *WhatsApp:* ${{phoneVal}}\\n` +
    `🎂 *Age:* ${{ageVal}} yrs\\n` +
    `📍 *City:* ${{cityVal}}\\n` +
    `🎯 *Program:* ${{progVal}}\\n` +
    `🤝 *Mode:* ${{modeVal}}\\n` +
    `⏰ *Best Time to Call:* ${{timeVal}}\\n` +
    `📝 *Health Goal / Note:* ${{noteVal}}\\n\\n` +
    `_Sent via Sangeeta Waghela Wellness Website_`;

  const waUrl = buildWhatsAppUrl(msg);

  // Switch to celebration state
  document.getElementById('directWhatsAppLink').href = waUrl;
  modalFormContainer.style.display = 'none';
  modalDoneContainer.style.display = 'block';

  // Open WhatsApp in new tab
  window.open(waUrl, '_blank', 'noopener');
  document.getElementById('consultForm').reset();
  document.getElementById('userCity').value = 'Kolhapur';
}}

// BMI Tool Calculations
function updateBMI() {{
  const h = parseFloat(document.getElementById('heightRange').value);
  const w = parseFloat(document.getElementById('weightRange').value);
  const a = parseInt(document.getElementById('ageInput').value);

  document.getElementById('heightVal').textContent = h + ' cm';
  document.getElementById('weightVal').textContent = w + ' kg';
  document.getElementById('ageVal').textContent = a + ' yrs';

  const hm = h / 100.0;
  const bmi = w / (hm * hm);
  const roundedBMI = bmi.toFixed(1);

  document.getElementById('bmiDisplay').textContent = roundedBMI;

  const badge = document.getElementById('bmiBadge');
  const note = document.getElementById('bmiNote');

  // Ideal weight range calculation (BMI 18.5 - 24.9)
  const minIdeal = Math.round(18.5 * hm * hm);
  const maxIdeal = Math.round(24.9 * hm * hm);
  document.getElementById('idealWeightDisplay').textContent = `${{minIdeal}} - ${{maxIdeal}} kg`;

  // Daily water target
  const waterTarget = (w * 0.04).toFixed(1);
  document.getElementById('waterGoalDisplay').textContent = `${{waterTarget}} - ${{(parseFloat(waterTarget) + 0.5).toFixed(1)}} Liters`;

  if (bmi < 18.5) {{
    badge.textContent = 'Underweight Range';
    badge.style.background = '#3B82F6';
    note.textContent = 'Focus on building healthy muscle and nourishment with balanced home meals.';
  }} else if (bmi < 25.0) {{
    badge.textContent = 'Healthy Range 🎉';
    badge.style.background = '#10B981';
    note.textContent = 'Great job! Maintain your healthy lifestyle, muscle tone, and steady energy.';
  }} else if (bmi < 30.0) {{
    badge.textContent = 'Overweight Range';
    badge.style.background = '#F59E0B';
    const excess = Math.round(w - maxIdeal);
    note.textContent = `You are approximately ${{excess}} kg above your healthy range. Sangeeta can design a gentle plan for you.`;
  }} else {{
    badge.textContent = 'Obese Range';
    badge.style.background = '#EF4444';
    const excess = Math.round(w - maxIdeal);
    note.textContent = `You are approximately ${{excess}} kg above your healthy range. Prioritizing metabolism and gradual fat loss is recommended.`;
  }}
}}
updateBMI();

function openModalWithBMI() {{
  const h = document.getElementById('heightRange').value;
  const w = document.getElementById('weightRange').value;
  const b = document.getElementById('bmiDisplay').textContent;
  const badge = document.getElementById('bmiBadge').textContent;
  
  openConsultationModal('Sustainable Weight Management');
  document.getElementById('userGoalNotes').value = `My BMI is ${{b}} (${{badge}}). Height: ${{h}}cm, Weight: ${{w}}kg. I would like a personalized diet and lifestyle plan.`;
}}

// Auto-popup Toast Logic (Polite, triggers after 12s if user hasn't opened modal)
let toastDismissed = false;
try {{
  toastDismissed = sessionStorage.getItem('toast_dismissed') === 'true';
}} catch(e){{}}

if (!toastDismissed) {{
  setTimeout(() => {{
    if (!modal.classList.contains('active') && !toastDismissed) {{
      document.getElementById('autoPopupToast').classList.add('active');
    }}
  }}, 12000);
}}

function dismissToast() {{
  document.getElementById('autoPopupToast').classList.remove('active');
  try {{ sessionStorage.setItem('toast_dismissed', 'true'); }} catch(e){{}}
}}
</script>

</body>
</html>
'''

# Write to both the original HTML file and index.html
with open('Sangeeta Waghela – Wellness Coach.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Generated site successfully! HTML size: {len(html_content)} bytes")
