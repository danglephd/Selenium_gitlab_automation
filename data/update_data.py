import json
import logging
import sys

filename = "data.json"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

try:
    logging.info(f"Reading JSON file: {filename}")

    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)

    logging.info(f"Loaded {len(data)} items")

    updated = 0
    skipped_done = 0
    skipped_no_path = 0

    for key, item in data.items():
        if item.get("test_state") == "Done":
            skipped_done += 1
            logging.info(f"[SKIP] {key}: test_state=Done")
            continue

        path = item.get("path")

        if not path:
            skipped_no_path += 1
            logging.warning(f"[SKIP] {key}: no path")
            continue

        old_path = path

        new_path = (
            path
            .replace("D:\\", "/media/dango/data1/")
            .replace("\\", "/")
        )

        if new_path != old_path:
            item["path"] = new_path
            updated += 1
            logging.info(f"[UPDATE] {key}")
            logging.info(f"         {old_path}")
            logging.info(f"      -> {new_path}")
        else:
            logging.info(f"[UNCHANGED] {key}: {path}")

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    logging.info("========================================")
    logging.info("Completed successfully")
    logging.info(f"Updated       : {updated}")
    logging.info(f"Skipped Done  : {skipped_done}")
    logging.info(f"No path       : {skipped_no_path}")
    logging.info("========================================")

except FileNotFoundError:
    logging.error(f"File not found: {filename}")
    sys.exit(1)

except json.JSONDecodeError as e:
    logging.error(f"Invalid JSON in {filename}: {e}")
    sys.exit(1)

except PermissionError:
    logging.error(f"Permission denied: {filename}")
    sys.exit(1)

except Exception as e:
    logging.exception(f"Unexpected error: {e}")
    sys.exit(1)