import sqlite3
import os


def search_mobile(db_folder, mobile):

    results = []

    try:

        db_files = [
            f for f in os.listdir(db_folder)
            if f.lower().endswith(".db")
        ]

    except:

        return results

    for db_file in db_files:

        db_path = os.path.join(
            db_folder,
            db_file
        )

        try:

            conn = sqlite3.connect(
                db_path
            )

            conn.row_factory = sqlite3.Row

            cur = conn.cursor()

            cur.execute(
                """
                SELECT *
                FROM MobileData
                WHERE Mobile=?
                """,
                (mobile,)
            )

            rows = cur.fetchall()

            conn.close()

            for row in rows:

                record = {}

                for column in row.keys():

                    value = row[column]

                    if value is None:
                        value = ""

                    if column.lower() == "address":

                        value = " ".join(
                            str(value)
                            .replace("!", " ")
                            .split()
                        )

                    record[column] = value

                results.append(
                    record
                )

        except:

            continue

    return results