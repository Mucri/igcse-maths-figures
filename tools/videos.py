"""Checked videos per lesson: V[n] = list of dict(id, title, channel, length, section, look).
Rule: at most 3 per lesson, each 10:00 or shorter, embedding allowed. Check the Wix article's own video first.
How checked: in Chrome, on https://www.youtube.com/robots.txt (no video opened or played), fetch('/watch?v=ID')
and read lengthSeconds, ownerChannelName, playableInEmbed and playabilityStatus. Search with fetch('/results?search_query=...').
Without Chrome: WebFetch the watch page; if the length cannot be confirmed, leave the video out and note it in PROGRESS.md."""

V = {
 # L1 checked 5 Dec 2026. Wix C1.1 video 4sGdVSdckbk (youeducate) is 12:08, over the limit, so not used.
 1: [dict(id="JXgduTLVjdg", title="GCSE Maths - Types of Numbers", channel="Cognito", length="6:45",
          section="1. Number Families", look="Covers the definitions of natural numbers, integers, primes, squares and cubes, rational and irrational numbers."),
     dict(id="cHRxksSFves", title="Prime factor trees - finding HCF + LCM (N)", channel="Mathsbuddy", length="5:33",
          section="2. Factors, Multiples and Prime Factors", look="Watch how the Venn diagram of prime factors gives both the HCF and the LCM."),
     dict(id="weiy8z-e-sg", title="Rational and irrational numbers - Corbettmaths", channel="corbettmaths", length="2:46",
          section="3. Rational Numbers, Irrational Numbers and Reciprocals", look="")],
}
