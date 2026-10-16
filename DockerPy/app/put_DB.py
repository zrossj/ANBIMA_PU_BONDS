from sqlalchemy import text, create_engine
import pandas as pd
from dotenv import load_dotenv
import logging
import os


log = logging.getLogger(__name__)
load_dotenv()


def put_DB(df: pd.DataFrame):

    log.info('Method called')

    

    # parameters for db conection
    user = os.getenv('user')
    password = os.getenv('password')
    host = os.getenv('host')
    port = os.getenv('port')
    database = os.getenv('db')

    uri = f'postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}'

    # creating engine with the database url passed
    engine = create_engine(uri)

    # query n.0 -> checks if the necessary table exists in DB.
    query0 = """select * from information_schema.tables WHERE table_name = 'br_treasury_titles';"""

    with engine.connect() as conn:
        res0 = conn.execute(text(query0)).fetchall()
        if len(res0) == 0:
            table_exists = False
        else:
            table_exists = True


    # Create table to store the data and set a constraint to evade the duplication of the data; 
    query = """ BEGIN;
                    CREATE TABLE IF NOT EXISTS br_treasury_titles
                    (   codigo_selic INT,
                        data_emissao date,
                        data_vencimento date,
                        tx_compra numeric, 
                        tx_venda numeric,
                        tx_indicativa numeric,
                        pu numeric, 
                        min_d0 numeric,
                        max_d0 numeric,
                        min_d1 numeric,
                        max_d1 numeric,
                        reference_date date
                    );
                    ALTER TABLE br_treasury_titles ADD CONSTRAINT "uniTiDaVen" UNIQUE (codigo_selic, data_vencimento, reference_date);
                COMMIT;
            """

    if not table_exists:
        cursor = engine.connect()
        try:
            cursor.execute(text(query))
            cursor.commit()
            cursor.close()
            log.info("table created.")


        except Exception as e:
            log.exception(f"table already exists - skiping and error alert:\n{e}")


    # Inserting the data 

    with engine.connect() as con:

        try:
            df.to_sql(name = 'br_treasury_titles', 
                con=con,
                schema='public',
                if_exists='append',
                index=False)
            
            log.info("data was inserted into the database.")
            

        except Exception as e:
            log.exception(f"dataset that was attempt to be inserted on db: {df}")
            log.exception(f"data was not inserted into the database. Error: {str(e)}")

    log.info('fully executed.')
    
    return None