#!/usr/bin/env python3
import re
import urllib.request
import hashlib
import sys

FORMULA_PATH = "Casks/zoneshare.rb"
WEBSITE_URL = "https://zoneshare.app/"

def get_website_html():
    req = urllib.request.Request(
        WEBSITE_URL,
        headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"}
    )
    with urllib.request.urlopen(req) as response:
        return response.read().decode("utf-8")

def parse_version(html):
    # Uses the exact same regex pattern as the livecheck block in zoneshare.rb:
    # regex(/href=.*?ZoneShare[._-]v?(\d+(?:\.\d+)+)\.dmg/i)
    match = re.search(r'href=.*?ZoneShare[._-]v?([0-9\.]+)\.dmg', html, re.IGNORECASE)
    if match:
        return match.group(1)
    
    # Fallback to hero-version span if needed
    match_hero = re.search(r'<span\s+id="hero-version">\s*v?([0-9\.]+)\s*</span>', html, re.IGNORECASE)
    if match_hero:
        return match_hero.group(1)
        
    raise ValueError("Could not find version matching livecheck regex in website HTML")

def get_current_formula_version():
    with open(FORMULA_PATH, "r") as f:
        content = f.read()
    match = re.search(r'version\s+"([^"]+)"', content)
    if match:
        return match.group(1)
    raise ValueError(f"Could not find version in {FORMULA_PATH}")

def calculate_sha256(url):
    print(f"Downloading {url} to calculate SHA256...")
    sha256_hash = hashlib.sha256()
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as response:
        while True:
            chunk = response.read(8192)
            if not chunk:
                break
            sha256_hash.update(chunk)
    return sha256_hash.hexdigest()

def update_formula(new_version, new_sha256):
    with open(FORMULA_PATH, "r") as f:
        content = f.read()
    
    # Update version and sha256 securely without regex group reference clashes
    content = re.sub(r'version\s+"[^"]+"', f'version "{new_version}"', content)
    content = re.sub(r'sha256\s+"[^"]+"', f'sha256 "{new_sha256}"', content)
    
    with open(FORMULA_PATH, "w") as f:
        f.write(content)
    print(f"Updated {FORMULA_PATH} to version {new_version} with sha256 {new_sha256}")

def main():
    try:
        html = get_website_html()
        latest_version = parse_version(html)
        current_version = get_current_formula_version()
    except Exception as e:
        print(f"Error fetching or parsing version: {e}", file=sys.stderr)
        sys.exit(1)
    
    print(f"Current formula version: {current_version}")
    print(f"Latest website version:  {latest_version}")
    
    if latest_version == current_version:
        print("Formula is already up-to-date.")
        return

    dmg_url = f"https://zoneshare.app/ZoneShare-{latest_version}.dmg"
    try:
        new_sha256 = calculate_sha256(dmg_url)
    except Exception as e:
        print(f"Error downloading DMG or calculating SHA256: {e}", file=sys.stderr)
        sys.exit(1)
    
    update_formula(latest_version, new_sha256)

if __name__ == "__main__":
    main()
