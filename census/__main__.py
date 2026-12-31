import sys

USAGE = "usage: python -m census validate [path/to/incidents.csv] | python -m census openfda [options] | python -m census nhtsa [options] | python -m census safetygate [options] | python -m census newcandidates PREVIOUS_DIR CURRENT_DIR --out PATH | python -m census site [--data PATH] [--out DIR] | python -m census posts [--data PATH] [--date YYYY-MM-DD] [--days N] [--out-dir DIR]"

if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "validate":
        from census.validate import main
    elif args and args[0] == "openfda":
        from census.openfda import main
    elif args and args[0] == "nhtsa":
        from census.nhtsa import main
    elif args and args[0] == "safetygate":
        from census.safetygate import main
    elif args and args[0] == "newcandidates":
        from census.newcandidates import main
    elif args and args[0] == "site":
        from census.site import main
    elif args and args[0] == "posts":
        from census.posts import main
    else:
        print(USAGE, file=sys.stderr)
        sys.exit(2)
    sys.exit(main(args[1:]))
