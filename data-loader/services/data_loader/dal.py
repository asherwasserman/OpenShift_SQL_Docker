import mysql.connector

SELECT_ALL_query = "SELECT * FROM data"

class DataAccessLayyer:


    def get_all_data(self):

        res = {}
        count = 0
        try:
            db = mysql.connector.connect(host="",
                                         user="root",
                                         port="3306",
                                         database="data")
            data = db.cursor()
            data.execute(SELECT_ALL_query)

            result = data.fetchall()

            # prints all the table
            for raw in result:
                res[count] = raw
                count += 1

            return res

        except Exception as ex:
            return {"error to get all. error: ": ex}

