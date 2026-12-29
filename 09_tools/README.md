# Tools

`lesson_overviews/` holds the lesson overview shown in every app. Edit the text in `lesson_overviews/overviews/<app>.html`, then run `python3 09_tools/lesson_overviews/build.py` to put it into the apps. It needs [pandoc](https://pandoc.org), which turns the LaTeX equations into MathML. The notes at the top of `build.py` explain the format.

`check_public.py` looks for instructor-only material before it is committed. It needs only Python 3.

```
git add ...
python 09_tools/check_public.py
```

It checks file names, and the text inside Word, PowerPoint, Excel, notebook, and text files. It can't read PDFs or images, so open those yourself. Review every hit. If one is a false alarm, add that exact path to `ALLOW` in the script.
