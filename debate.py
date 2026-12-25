"""Two Claudes argue about your idea before you pay for it. Needs Claude Code (the `claude` command).

python debate.py "ETH fell 69% from its top. It can't fall much more, so I buy now."
"""
import datetime, shutil, subprocess, sys, tempfile
if len(sys.argv) < 2: sys.exit(__doc__)
if not shutil.which("claude"): sys.exit("Install Claude Code first: https://code.claude.com")
sys.stdout.reconfigure(encoding="utf-8")         # Windows terminals choke on arrows without this
idea = sys.argv[1]
def ask(model, text):                             # an empty folder, so the answer comes from the prompt alone
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run([shutil.which("claude"), "-p", "--model", model], input=text, capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=300)
    if r.returncode: sys.exit(r.stderr or r.stdout)
    return r.stdout.strip()
attack = ask("opus", f"""My idea: {idea}
You disagree with me. Do not be polite.
Give me the 3 strongest reasons I am wrong. Put a number in each one.
Then write: "I would change my mind if..." and finish the line.
Max 120 words. Simple words. If you are not sure about a number, say so.""")
print("THE ATTACKER (Opus)\n\n" + attack + "\n")
check = ask("sonnet", f"""Another AI wrote this about my idea.
My idea: {idea}

{attack}

Find its weakest point. Check the maths in every line.
Then name one fact I must look up myself before I decide.
Max 90 words. Simple words.""")
print("THE CHECKER (Sonnet)\n\n" + check + "\n")
card = ask("opus", f"""My idea: {idea}
Two AIs answered:
{attack}
---
{check}

Don't decide for me. Write my decision card, 5 lines:
1. What I believe. 2. The best reason I'm wrong. 3. What I check today. 4. The most I can lose, in dollars: [I fill this]. 5. The date I look again.
Today is {datetime.date.today()}. Max 80 words.""")
print("YOUR CARD\n\n" + card)
with open("debate.md", "w", encoding="utf-8") as f: f.write(f"# {idea}\n\n## Opus attacks\n\n{attack}\n\n## Sonnet checks\n\n{check}\n\n## My card\n\n{card}\n")
