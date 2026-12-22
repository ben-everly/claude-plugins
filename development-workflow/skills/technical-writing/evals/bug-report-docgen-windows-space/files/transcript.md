**User:** `docgen build` crashes on windows when the project folder has a space
in the path. ana hit it, here's what she gets:

```
Traceback (most recent call last):
  File "C:\Users\Ana Lopez\AppData\Local\Programs\Python\Python312\Scripts\docgen.exe\__main__.py", line 7, in <module>
  File "C:\Users\Ana Lopez\AppData\Local\Programs\Python\Python312\Lib\site-packages\docgen\cli.py", line 41, in main
    return commands[args.command](args)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Ana Lopez\AppData\Local\Programs\Python\Python312\Lib\site-packages\docgen\cli.py", line 88, in cmd_build
    build_project(Path.cwd(), out_dir=args.out)
  File "C:\Users\Ana Lopez\AppData\Local\Programs\Python\Python312\Lib\site-packages\docgen\build.py", line 52, in build_project
    render_page(page, out_dir)
  File "C:\Users\Ana Lopez\AppData\Local\Programs\Python\Python312\Lib\site-packages\docgen\build.py", line 23, in render_page
    subprocess.run(cmd.split(), check=True)
  File "C:\Users\Ana Lopez\AppData\Local\Programs\Python\Python312\Lib\subprocess.py", line 548, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\Ana Lopez\AppData\Local\Programs\Python\Python312\Lib\subprocess.py", line 1026, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "C:\Users\Ana Lopez\AppData\Local\Programs\Python\Python312\Lib\subprocess.py", line 1538, in _execute_child
    hp, ht, pid, tid = _winapi.CreateProcess(executable, args,
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [WinError 2] The system cannot find the file specified
```

same project builds fine on my mac. ana's on windows 11 with docgen 3.2.0.
happens every time if the project is in something like
`C:\Users\Ana Lopez\projects\handbook`. if she moves it to
`C:\projects\handbook` it builds fine, so that's the workaround for now. three
of our five tech writers are on windows so it's blocking them.

**Assistant:** Looking at `repo/docgen/build.py`: `render_page` builds the
pandoc command as one string and runs `subprocess.run(cmd.split(), check=True)`
(line 23). Splitting on whitespace breaks any path with a space into two
arguments, so Windows looks for an executable or file that doesn't exist.

**User:** makes sense. expected is it just builds, wherever the project lives.
also put in that it should handle paths with non-ascii characters, like a `José`
folder. nobody's tried that but it's the same kind of thing and i want it
covered.
