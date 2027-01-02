========
Usage
========

To use pyrpo in a project::

	import pyrpo

To use pyrpo as a shell command:

.. .. program-output:: pyrpo --help

::

    Usage: pyrpo [-h] [-v] [-q] [-s .] [-r <pip||full|status|hgsub|thg>] [--thg]

    Options:
      -h, --help            show this help message and exit
      -s SCAN, --scan=SCAN  Path to scan, or - to read paths from stdin
      --input-from-stdin    Read scan paths from stdin, one per line (like -s -)
      -0, --null            Read NUL-separated paths from stdin
      -r REPORTS, --report=REPORTS
                            pip || full || status || hgsub || thg
      --thg                 Write a thg-reporegistry.xml file to stdout
      --template=REPORT_TEMPLATE
                            Report template
      -v, --verbose         
      -q, --quiet 
