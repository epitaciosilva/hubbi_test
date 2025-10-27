import csv
import io

from .models import AutoPart


def import_autoparts_csv(sheet):
    errors = []
    sheet = io.StringIO(sheet)
    parts = csv.reader(sheet)

    # Cut Header of CSV File
    next(parts)

    for part in parts:
        try:
            AutoPart.objects.get_or_create(name=part[0], price=part[1], quantity=part[2], description=part[3])
        except Exception as e:
            errors.append({"row": part, "error": str(e)})

    return errors
