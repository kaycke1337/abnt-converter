import argparse

from abnt_converter.pipeline import run_pipeline


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Normalize documents to an ABNT-style DOCX")
    parser.add_argument("input_path")
    parser.add_argument("output_path")
    args = parser.parse_args(argv)
    run_pipeline(args.input_path, args.output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
