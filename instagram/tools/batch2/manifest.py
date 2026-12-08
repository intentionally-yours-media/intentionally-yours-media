"""Batch 2 manifest: every feed post, reel and story with its time, media, caption, first comment and link."""
import json
RAW = "https://raw.githubusercontent.com/intentionally-yours-media/intentionally-yours-media/main/instagram/"
FEED, EXTRA = RAW + "2026-batch2/", RAW + "2026-batch2-extras/"
CDN = "https://cdn.shopify.com/s/files/1/0778/7403/6830/files/"
STORE = "https://itsintentionallyyours.com/products/"
PLANNER = "https://www.amazon.com/dp/B0HS93YBTL"
WORKBOOK = STORE + "the-intentional-agent-business-planning-workbook-printable"
KIDS = {"ww": STORE + "winter-wonder-coloring-pages-for-kids-printable",
        "ci": STORE + "kids-weekly-check-in-worksheet-printable-3-styles",
        "hk": STORE + "holiday-kindness-coloring-pages-for-kids-printable",
        "by": STORE + "my-brave-year-coloring-pages-for-kids-printable",
        "bundle": STORE + "winter-break-kids-bundle-30-affirmation-coloring-pages-weekly-check-in-printable"}

TAG_AGENT = "#realestateagent #realtorlife #realestateplanner #2027planner #realestatebusiness #businessplanning #realtortips #agentlife #goalsetting #realtorsofinstagram"
TAG_KIDS = "#printablesforkids #coloringpagesforkids #kidsactivities #winterbreak #kidsprintables #homeschoolmom #classroomparty #screenfreeactivities #momlife #intentionallyyours"
TAG_MIND = "#intentionalliving #yearendreflection #newyeargoals #2027goals #journalprompts #slowsunday #wordoftheyear #selfreflection #mindfulliving #intentionallyyours"

def img(url, alt): return {"kind": "image", "url": url, "alt": alt}
def vid(url): return {"kind": "video", "url": url}

items = []
def add(id, type, when, media, text="", first="", link=None, note=""):
    items.append(dict(id=id, type=type, when=when, media=media, text=text, firstComment=first, link=link, note=note))

# ---------------- Feed ----------------
add("F11", "post", "2026-12-16T07:30:00-05:00", [
    img(FEED + "F11_cover_v2.jpg", "Winter Wonder coloring pages: 10 winter pages to print tonight, ages 4 to 8, part of the Winter Break Bundle for $4.99."),
    img(CDN + "ww_1.jpg", "Winter Wonder Coloring Pages for Kids product image."),
    img(CDN + "ww_2.jpg", "Pages from the Winter Wonder coloring pack.")],
    "Winter break has a lot of hours in it. ❄️\n\nWinter Wonder is 10 coloring pages with no holidays in sight: mittens on a clothesline, a bunny in the snowy woods, penguins, sledding and a cozy village at night. Thick lines and big spaces made for crayons, ages 4 to 8.\n\nIt's part of the Winter Break Kids Bundle: 30 coloring pages (Winter Wonder, Holiday Kindness and My Brave Year) plus the Kids Weekly Check-In, all for $4.99. Instant download, and you can print as many copies as your crew needs.\n\nShop at itsintentionallyyours.com",
    TAG_KIDS)
add("F12", "post", "2026-12-17T07:30:00-05:00",
    [img(FEED + f"F12_{i}.jpg", a) for i, a in enumerate([
        "Agents, read this before January: the four numbers that decide your 2027.",
        "Number 1, your Net Goal: what your life plan actually costs, after taxes and your split.",
        "Number 2, closings: Net Goal divided by your average commission. Example: $180,000 divided by $9,000 is 20 closings.",
        "Number 3, appointments: closings divided by your close rate. Example: 20 closings at 50% is 40 appointments.",
        "Number 4, conversations a day: appointments divided by your conversion rate, spread across your working days. Example: about 2 a day.",
        "Find yours in The Intentional Agent 2027 planner, in navy, plum or green."], 1)],
    "Four numbers decide your 2027. Most agents only ever set the first one.\n\n1. Your Net Goal: what the life you want actually costs\n2. Closings: Net Goal ÷ average commission\n3. Appointments: closings ÷ your close rate\n4. Conversations a day: appointments ÷ your conversion rate, spread over your working weeks\n\nThe Intentional Agent walks you through all four with your own numbers, then keeps the daily one in front of you every week.\n\nSave this for your planning session. Link in bio.",
    TAG_AGENT)
add("F13", "post", "2026-12-18T07:30:00-05:00", [
    img(FEED + "F13_cover.jpg", "Kids Weekly Check-In: a weekly check-in kids fill in themselves, 3 styles in one printable, $4.99."),
    img(CDN + "ci_1.jpg", "Kids Weekly Check-In Worksheet product image."),
    img(CDN + "ci_2.jpg", "The three Kids Weekly Check-In styles.")],
    "A five-minute Sunday habit for the little ones. 🌱\n\nThe Kids Weekly Check-In is a page kids fill in themselves to look back on their week and look ahead to the next one. Three styles in one printable: Adventure, Sunshine and Classic, so every kid can pick their favorite.\n\nA calm way to start the new year's routine. $4.99, instant download.\n\nWant more for winter break? The Winter Break Kids Bundle includes the Check-In plus 30 coloring pages, for the same $4.99.\n\nShop at itsintentionallyyours.com",
    TAG_KIDS.replace("#winterbreak", "#kidsroutine"))
add("F14", "post", "2026-12-20T07:00:00-05:00", [img(FEED + "F14.jpg", "Three questions for a quiet Sunday: What am I proud of this year? What am I ready to leave behind? What do I want more of in 2027?")],
    "Before 2026 closes, give yourself one quiet hour.\n\nWhat am I proud of this year?\nWhat am I ready to leave behind?\nWhat do I want more of in 2027?\n\nWrite the answers down. They make a better starting point for next year than any number.\n\nSave this for tonight.",
    TAG_MIND)
add("F15", "post", "2026-12-21T07:30:00-05:00", [img(FEED + "F15.jpg", "The Business Planning Workbook as a printable download, $15, instant download, shown in green, navy and plum.")],
    "No shipping. No waiting. Plan your 2027 tonight.\n\nThe Business Planning Workbook is the full planning guide on its own: your life aspirations, your Net Goal, the conversation math and your year at a glance, plus a bonus Conversation Game Plan.\n\nAs a printable download it's $15 and lands in your inbox right after checkout. Print it, grab a pen, and you'll have your 2027 numbers before the holidays are over.\n\nShop at itsintentionallyyours.com",
    TAG_AGENT)
add("F16", "post", "2026-12-22T07:30:00-05:00", [
    img(FEED + "F16_cover_v2.jpg", "Print tonight, color tomorrow: 10 holiday kindness coloring pages, ages 4 to 8, part of the Winter Break Bundle for $4.99."),
    img(CDN + "hk_1.jpg", "Holiday Kindness Coloring Pages for Kids product image."),
    img(CDN + "hk_2.jpg", "Pages from the Holiday Kindness coloring pack."),
    img(CDN + "hk_3.jpg", "More pages from the Holiday Kindness coloring pack.")],
    "Print tonight. Color tomorrow. 🎄\n\nHoliday Kindness is 10 coloring pages for ages 4 to 8: gingerbread, cocoa, stockings on the mantel, a snowman, a snow globe and more. Perfect for the kids' table, a classroom party or a slow morning at home.\n\nGet it in the Winter Break Kids Bundle: 30 coloring pages plus the Kids Weekly Check-In for $4.99. Instant download, print as many as you need.\n\nShop at itsintentionallyyours.com",
    TAG_KIDS.replace("#winterbreak", "#christmasactivities"))
add("F17", "post", "2026-12-23T07:30:00-05:00",
    [img(FEED + f"F17_{i}.jpg", a) for i, a in enumerate([
        "Big January goals tend to fade by February. Here's the fix.",
        "A goal without a weekly check-in is a wish.",
        "The fix: a Weekly CEO Meeting. 30 minutes every Sunday. Look back, score your habits, check every deal.",
        "Then pick your top three for next week. Not ten. Three.",
        "Built into every week of The Intentional Agent 2027 planner."], 1)],
    "Big January goals have a way of fading by February. The goal usually isn't the problem. Nobody looks at it again.\n\nThe fix is a 30-minute meeting with yourself every Sunday:\n• Look back at the week\n• Score your daily habits against your goal\n• Check every active deal and its next step\n• Pick your top three for next week\n\nThe Intentional Agent has a Weekly CEO Meeting built into all 52 weeks of 2027. Link in bio.",
    TAG_AGENT)
add("F18", "post", "2026-12-27T07:00:00-05:00", [img(FEED + "F18.jpg", "What does a 10 look like? Rate family, health, career, money, adventure and giving back out of 10, then write what a 10 would look like in 2027.")],
    "A slow Sunday exercise for the last week of the year.\n\nRate each area of your life from 1 to 10 as it stands today: family, health, career, money, adventure, giving back.\n\nThen, for each one, write one line about what a 10 would look like in 2027. Not a resolution. Just a picture.\n\nThat list is where a good plan starts. Save this for a quiet hour.",
    TAG_MIND)
add("F19", "post", "2026-12-29T07:30:00-05:00", [
    img(FEED + "F19_cover_v2.jpg", "My Brave Year coloring pages: 9 coloring pages plus a My Big Year goals page, ages 4 to 8, part of the Winter Break Bundle for $4.99."),
    img(CDN + "by_1.jpg", "My Brave Year Coloring Pages for Kids product image."),
    img(CDN + "by_2.jpg", "Pages from the My Brave Year coloring pack.")],
    "Family goals night, kid edition. ⭐\n\nMy Brave Year is 9 coloring pages plus a \"My Big Year\" goals page where kids write or draw what they want to try in 2027. Color together, then share your goals around the table.\n\nAges 4 to 8. Part of the Winter Break Kids Bundle: 30 coloring pages plus the Kids Weekly Check-In for $4.99, instant download.\n\nShop at itsintentionallyyours.com",
    TAG_KIDS.replace("#winterbreak", "#newyearwithkids"))
add("F20", "post", "2026-12-30T07:30:00-05:00", [img(FEED + "F20.jpg", "Pick your word for 2027: Focus, Steady, Bold, Grow, Present, Brave, Ease, Build, Trust.")],
    "One word for the whole year. What's yours? 👇\n\nFocus. Steady. Bold. Grow. Present. Brave. Ease. Build. Trust.\n\nPick one, or bring your own, and tell us in the comments. Then write it somewhere you'll see it every week.",
    TAG_MIND)
add("F21", "post", "2026-12-31T07:30:00-05:00", [img(FEED + "F21.jpg", "December 31: Tomorrow, page one. The Intentional Agent 2027 planners in navy, plum and green.")],
    "Tomorrow, page one.\n\nThank you for spending the end of 2026 with us. Here's to a year you plan on purpose: the life first, then the numbers, then one good week at a time.\n\nHappy New Year from Intentionally Yours. 🥂",
    TAG_AGENT)

# ---------------- Reels (7:00 PM) ----------------
add("R4", "reel", "2026-12-16T19:00:00-05:00", [vid(EXTRA + "R4_countdown.mp4")],
    "16 days to page one. 📘\n\nEvery month opens with a plan. Every week has room for your people. Every Sunday ends with a CEO Meeting.\n\nThe Intentional Agent 2027, in navy, plum and green. Link in bio.", TAG_AGENT, note="track 02 Momentum")
add("R5", "reel", "2026-12-18T19:00:00-05:00", [vid(EXTRA + "R5_ceo_meeting.mp4")],
    "The Weekly CEO Meeting in 5 steps:\n\n1. Look back: wins, what worked, what didn't\n2. Score your daily habits\n3. Check every active deal\n4. List who you'll follow up with\n5. Pick your top three\n\n30 minutes, every Sunday. It's built into every week of The Intentional Agent 2027. Link in bio.", TAG_AGENT, note="track 03 Clear Path")
add("R6", "reel", "2026-12-21T19:00:00-05:00", [vid(EXTRA + "R6_daily_number.mp4")],
    "Find your daily number tonight. No shipping required.\n\nNet Goal → closings → appointments → conversations a day. The Business Planning Workbook walks you through it with your own numbers (the ones here are just an example).\n\n$15 printable download at itsintentionallyyours.com", TAG_AGENT, note="track 04 Daily Number")
add("R7", "reel", "2026-12-28T19:00:00-05:00", [vid(EXTRA + "R7_what_a_10.mp4")],
    "What does a 10 look like?\n\nFamily. Health. Career. Money. Adventure. Giving back.\n\nRate each one today, then write what a 10 would look like in 2027. Save this for a quiet hour this week.", TAG_MIND, note="track 05 Golden Hour")
add("R8", "reel", "2026-12-29T19:00:00-05:00", [vid(EXTRA + "R8_pick_your_word.mp4")],
    "Pick your word for 2027. 👇\n\nFocus, steady, bold, grow, present, brave, ease, build, trust, or your own. Comment it below and we'll cheer you on all year.", TAG_MIND, note="track 06 Breakthrough")
add("R9", "reel", "2026-12-30T19:00:00-05:00", [vid(EXTRA + "R9_first_week.mp4")],
    "Plan your first week of 2027 on Sunday, January 3.\n\nThree goals for the week. Up to 20 people to reach out to. The month at a glance.\n\nYour first week starts on page one of The Intentional Agent. Link in bio.", TAG_AGENT, note="track 07 Forward")

# ---------------- Stories ----------------
add("S9", "story", "2026-12-17T12:00:00-05:00", [img(CDN + "ww_1.jpg", "Winter Wonder coloring pages")], link=KIDS["bundle"], note="image story")
add("S10", "story", "2026-12-18T12:00:00-05:00", [vid(EXTRA + "S10_plan_your_week.mp4")], note="track 07 Forward")
add("S11", "story", "2026-12-19T12:00:00-05:00", [img(CDN + "ci_1.jpg", "Kids Weekly Check-In")], link=KIDS["ci"], note="image story")
add("S12", "story", "2026-12-20T19:30:00-05:00", [vid(EXTRA + "S12_three_questions.mp4")], note="track 05 Golden Hour")
add("S13", "story", "2026-12-21T12:00:00-05:00", [vid(EXTRA + "S13_gift.mp4")], link=PLANNER, note="track 02 Momentum")
add("S14", "story", "2026-12-22T18:00:00-05:00", [img(CDN + "hk_1.jpg", "Holiday Kindness coloring pages")], link=KIDS["bundle"], note="image story")
add("S15", "story", "2026-12-23T12:00:00-05:00", [img(CDN + "ww_2.jpg", "Winter Wonder coloring pages")], link=KIDS["bundle"], note="image story")
add("S16", "story", "2026-12-24T12:00:00-05:00", [vid(EXTRA + "S16_rest.mp4")], note="track 05 Golden Hour")
add("S17", "story", "2026-12-26T12:00:00-05:00", [vid(EXTRA + "S17_six_days.mp4")], link=PLANNER, note="track 08 Big Year")
add("S18", "story", "2026-12-28T12:00:00-05:00", [img(CDN + "by_1.jpg", "My Brave Year coloring pages")], link=KIDS["bundle"], note="image story")
add("S19", "story", "2026-12-30T12:00:00-05:00", [vid(EXTRA + "S19_your_word.mp4")], note="track 03 Clear Path")
add("S20", "story", "2026-12-31T12:00:00-05:00", [vid(EXTRA + "S20_page_one.mp4")], link=PLANNER, note="track 08 Big Year")

items.sort(key=lambda x: x["when"])
json.dump(items, open("/home/claude/build/out/batch2.json", "w"), indent=1, ensure_ascii=False)
print(len(items), "items:", sum(i["type"] == "post" for i in items), "feed,", sum(i["type"] == "reel" for i in items), "reels,", sum(i["type"] == "story" for i in items), "stories")
