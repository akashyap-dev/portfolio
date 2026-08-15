#!/usr/bin/env python3
"""
Adit Kashyap Portfolio - Universal Cross-Page Sync Engine
Run: python manage.py
"""

import os
import re
import subprocess
import sys

CONFIG = {
    "1": {
        "name": "Projects",
        "file": "projects.html",
        "gradient": "linear-gradient(135deg, #2997ff, #0051a8)",
        "svg": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>',
        "default_meta": "Build • System",
        "stat_label": "Projects"
    },
    "2": {
        "name": "Experience & Mentorships",
        "file": "experience.html",
        "gradient": "linear-gradient(135deg, #ff9500, #c93b00)",
        "svg": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/></svg>',
        "default_meta": "Leadership • Mentorship",
        "stat_label": "Mentorships"
    },
    "3": {
        "name": "Certificates",
        "file": "certificates.html",
        "gradient": "linear-gradient(135deg, #af52de, #5856d6)",
        "svg": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="5"/><path d="M8.5 13L6 21l6-3 6 3-2.5-8"/></svg>',
        "default_meta": "Verified Credential",
        "stat_label": "Credentials"
    },
    "4": {
        "name": "Awards & Honors",
        "file": "awards.html",
        "gradient": "linear-gradient(135deg, #ffd60a, #b38600)",
        "svg": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h2"/><path d="M18 9h2a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2h-2"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.45 1-1 1H7v4h10v-4h-2c-.55 0-1-.45-1-1v-2.34"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2z"/></svg>',
        "default_meta": "Honor • Distinction",
        "stat_label": "Honors"
    },
    "5": {
        "name": "Skills & Capabilities",
        "file": "skills.html",
        "gradient": "linear-gradient(135deg, #30d158, #0b8043)",
        "svg": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>',
        "default_meta": "Domain Core",
        "stat_label": "Skills"
    }
}

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def update_stat_counter(filepath, label_keyword):
    if not os.path.exists(filepath):
        return
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Matches: <div class="stat-num">3</div><div class="stat-label">...Projects...</div>
    pattern = rf'(<div class="stat-num">)(\d+)(</div>\s*<div class="stat-label">[^<]*{label_keyword})'
    match = re.search(pattern, content, re.IGNORECASE)
    if match:
        old_val = int(match.group(2))
        new_val = old_val + 1
        content = content[:match.start(2)] + str(new_val) + content[match.end(2):]
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"📊 Auto-updated '{label_keyword}' count to {new_val} in {filepath}")

def sync_skills_page(tags, source_title):
    skills_file = "skills.html"
    if not os.path.exists(skills_file) or not tags:
        return

    with open(skills_file, "r", encoding="utf-8") as f:
        content = f.read()

    new_skills_added = 0
    for tag in tags:
        # If tag is not already mentioned in skills.html
        if tag.lower() not in content.lower():
            new_skill_tile = f'''
            <!-- Auto-synced from {source_title} -->
            <article class="tile">
              <div class="tile-icon" style="background: linear-gradient(135deg, #30d158, #0b8043);">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
              </div>
              <div class="tile-content" style="flex: 1;">
                <div class="tile-meta">Applied Capability</div>
                <h3 class="tile-title">{tag}</h3>
                <p class="tile-desc">Developed and applied through hands-on project work in {source_title}.</p>
              </div>
            </article>'''

            card_list_pattern = r'(<div class="card-list"[^>]*>)'
            content = re.sub(card_list_pattern, r'\1' + new_skill_tile, content, count=1)
            new_skills_added += 1

    if new_skills_added > 0:
        with open(skills_file, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"⭐ Auto-synced {new_skills_added} new skill(s) into skills.html")

def main():
    clear()
    print("=" * 60)
    print("   ADIT KASHYAP PORTFOLIO MANAGER (UNIVERSAL SYNC)")
    print("=" * 60)
    print("\nWhere would you like to add new content?\n")
    print("  Projects (Law101, Jarvis Finance, AI systems)")
    print("  Experience & Mentorships (Internships, Club leadership)")
    print("  Certificates (Verified credentials, diplomas)")
    print("  Awards & Honors (Exhibitions, MUN honors)")
    print("  Skills & Tooling (Direct skill entry)")
    print("  [0] Exit\n")

    choice = input("Select option (1-5): ").strip()
    if choice not in CONFIG:
        print("Exiting.")
        sys.exit(0)

    target = CONFIG[choice]
    filepath = target["file"]

    if not os.path.exists(filepath):
        print(f"\n❌ Error: File '{filepath}' not found.")
        return

    print(f"\n--- Adding to: {target['name']} ({filepath}) ---")

    # 1. Inputs
    title = input("1. Title (e.g. Supreme Court Judicial Internship): ").strip()
    if not title:
        print("Title cannot be empty.")
        return

    meta_input = input(f"2. Subtitle / Date [default: {target['default_meta']}]: ").strip()
    meta = meta_input if meta_input else target["default_meta"]

    print("3. Description (Type 1-5 sentences):")
    desc = input("   > ").strip()

    tags_input = input("4. Tags / Associated Skills (comma-separated, e.g. Constitutional Law, AI APIs): ").strip()
    tags = [t.strip() for t in tags_input.split(",") if t.strip()]

    # 2. Build HTML Tile
    pills_html = ""
    if tags:
        pills_span = "".join([f'\n                  <span class="pill" style="cursor:default;">{t}</span>' for t in tags])
        pills_html = f'''
                <div class="pill-row" style="margin: 12px 0 0 0;">{pills_span}
                </div>'''

    new_tile = f'''
            <!-- Added via manage.py -->
            <article class="tile">
              <div class="tile-icon" style="background: {target['gradient']};">
                {target['svg']}
              </div>
              <div class="tile-content" style="flex: 1;">
                <div class="tile-meta">{meta}</div>
                <h3 class="tile-title">{title}</h3>
                <p class="tile-desc">
                  {desc}
                </p>{pills_html}
              </div>
            </article>'''

    # 3. Update the Target Page
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    card_list_pattern = r'(<div class="card-list"[^>]*>)'
    if re.search(card_list_pattern, content):
        content = re.sub(card_list_pattern, r'\1' + new_tile, content, count=1)
    else:
        print("❌ Could not find `<div class=\"card-list\">` in file.")
        return

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"\n✅ Successfully updated {filepath}!")

    # 4. Automatically Sync Skills & Stats across index.html & skills.html
    if choice != "5":
        sync_skills_page(tags, title)
    update_stat_counter("index.html", target["stat_label"])
    update_stat_counter(filepath, target["stat_label"])

    # 5. Git Commit & Push
    git_choice = input("\nPush all updated pages to GitHub now? (y/n): ").strip().lower()
    if git_choice == "y":
        try:
            subprocess.run(["git", "add", "."], check=True)
            subprocess.run(["git", "commit", "-m", f"Add {title} and auto-sync portfolio"], check=True)
            subprocess.run(["git", "push"], check=True)
            print("\n🚀 All pages synced and pushed to GitHub live!")
        except Exception as e:
            print(f"\n⚠️ Git error: {e}")

if __name__ == "__main__":
    main()