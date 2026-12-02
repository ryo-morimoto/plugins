import sys, pathlib
pathlib.Path("attempted.marker").write_text("x")
raise SystemExit("ImportError: missing dependency 'billing_sdk'")
