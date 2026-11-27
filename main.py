"""Monday, Reviewed in One Line - a one-line review, judged on funniness.

This entry is written for the make.fun bounty 'Monday, Reviewed in
One Line', where a whole weekday gets the treatment usually reserved
for disappointing hotels and films that waste a Friday night: a
review, compressed into a single line, scored by how funny it is.

The review format is the joke engine here. Star ratings carry an
authority that a plain complaint never does, so the line opens like
a verdict from a critic who has seen the product before and did not
order it again. Everything after the rating is evidence for the
prosecution, itemised the way a real review itemises grievances.

The rating itself is one star, the minimum the form allows. Zero
stars would look like a system error; one star says the reviewer
checked carefully, found almost nothing to praise, and is being
generous only because the week technically started on time.

Monday's crimes are listed in escalating order: it arrived
uninvited, it consumed the entire weekend, and then, as the final
insult, it scheduled a 9 a.m. meeting, the bureaucratic equivalent
of an encore nobody applauded for. The meeting lands last because
it converts a bad mood into a calendar obligation.

The line is built to be read in one breath and quoted in one
message, which is all the space a Monday deserves.

There is no appeal process and no management response attached;
Monday has read this review every week for years and has shown
no interest in improving, which the critic notes with regret.
"""

from pathlib import Path

ENTRY = "Monday gets one star: arrived uninvited, ate the whole weekend, and still had the nerve to book a 9 a.m. meeting."


def monday_review_holds_up(text: str) -> bool:
    """Check the line still behaves like a review, not a rant.

    A qualifying review stays on one line, keeps under the 200
    character ceiling, and shows its star rating up front so the
    verdict is unmistakable before the evidence begins.
    """
    return (
        "\n" not in text
        and 0 < len(text) < 200
        and "one star" in text
        and text.startswith("Monday")
    )


def main() -> None:
    assert monday_review_holds_up(ENTRY), "the review must stay one line, rated, and brief"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
