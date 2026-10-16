#%%
import datetime as dt
from app.data_processing import data_processing
from app.put_DB import put_DB
from app.table_load import load_tables_pandas
from app.SeleniumWebDriver import SeleniumWebDriver
import logging



log = logging.getLogger(__name__)
logging.basicConfig(filename = 'app.log', level = logging.INFO)

start_datetime = dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S %z %Z')
log.info(f'\n***START***\nStarting main.py at: {start_datetime}')


url = 'https://www.anbima.com.br/pt_br/informar/taxas-de-titulos-publicos.htm'

#%%

driver = SeleniumWebDriver()
html_tables_and_date = driver.get_data_tables(url)
df_raw = load_tables_pandas(html_tables_and_date['tables'])
df = data_processing(df_raw, html_tables_and_date['reference_date'])
put_DB(df)

print("All process completed successfully")
log.info('\n***END***')
