import datetime as dt
from PIL import Image
from pathlib import Path
from os import environ
from math import floor
import subprocess

gitRepo = Path("/home/draki/Nextcloud/Projects/Programming/gh-pixel-art")
gitStartYear = 2017
dir = Path(__file__).parent
image = dir / "dragon.png"
maxNumCommits = 4
maxR = 255


def doCommit(time: dt.datetime):
    time_iso = time.isoformat()
    timestampFile = gitRepo / "timestamp.txt"
    timestampFile.write_text(time_iso)
    env = environ.copy()
    env["GIT_AUTHOR_DATE"] = time_iso
    env["GIT_COMMITTER_DATE"] = time_iso
    # subprocess.run(["git", "add", "-A"], cwd=gitRepo)
    subprocess.run(
        ["git", "commit", "-a", "-m", f"Commit for {time_iso}"], cwd=gitRepo, env=env
    )


def main():
    img = Image.open(image)
    pixels = img.load()
    assert pixels is not None
    weeks, days = img.size
    for week0 in range(weeks):
        week = week0 + 1
        for day0 in range(days):
            day = day0 + 1
            thisPx = pixels[week0, day0]
            assert isinstance(thisPx, tuple)
            r, _, _, _ = thisPx
            numCommits = floor(r / maxR * maxNumCommits)

            thisDate = dt.datetime.fromisocalendar(gitStartYear, week, day)
            thisTime = thisDate - dt.timedelta(hours=12)

            print(f"week {week:2d} day {day:2d}: {numCommits} commits, date={thisTime}")
            for i in range(numCommits):
                thisTime += dt.timedelta(minutes=10)
                print(f"Commit: {i}, time={thisTime}")
                doCommit(thisTime)
                # break
            # break
        # break


if __name__ == "__main__":
    main()
