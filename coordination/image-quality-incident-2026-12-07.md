# Incident: media ownership lead cover
The approved original was not transferred; a 2,602-byte low-resolution substitute was mistakenly published. Manager reported degraded quality in both FA and EN on 7 Dec.
Immediate mitigation: restore the previous lead section in both homepages, remove the defective figure from both article pages, preserve text/URLs and the classic story record; quarantine this report from image-led lists. Do not publish a low-quality substitute or assume HTML dimensions are image dimensions.
New homepage checks decode covers, inspect real resolution, reject small/blank images and invalid wide overrides. Add PR/push checks for changed covers. Direct main pushes are not blocked without owner-enforced required checks/branch protection; current GitHub Pages automatic deploy may precede checks. Require approved full-size image and visual QA before clearing quarantine.
No Telegram send, no change to unrelated article text. Tests/deployment pending at time of commit.
