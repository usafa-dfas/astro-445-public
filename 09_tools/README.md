# Tools

`check_public.py` looks for instructor-only material before it is committed. It needs only Python 3.

```
git add ...
python 09_tools/check_public.py
```

It checks file names, and the text inside Word, PowerPoint, Excel, notebook, and text files. It can't read PDFs or images, so open those yourself. Review every hit. If one is a false alarm, add that exact path to `ALLOW` in the script.
