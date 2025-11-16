import pandas as pd
import logging
from bs4 import BeautifulSoup
import re

# logging config for log files;
log = logging.getLogger(__name__)



# This function bellow receives a list containing html tables that were scraped with selenium and beautiful soup and transforms it in pandas


def _raw_pandas_tables_(html_tables: list) -> list[pd.DataFrame]:

    """
    This function will filtered only the right html tables with relevant data that comes from getting all html raw tables from page source.
    """

    filtered_tables = []
    for html_table in html_tables:

        match = html_table.find('td')
        if match and match.text == 'Títulos Públicos Federais':
            filtered_tables.append(html_table)
        
    
    return filtered_tables



def load_tables_pandas(html_tables: list) -> list[pd.DataFrame]:        

    log.info('method called')

    html_tables_filtered = _raw_pandas_tables_(html_tables)

    log.info('inside function _raw_pandas_tables_ executed')
    
    dfs = []
    for soup_table in html_tables_filtered:
        
        row_set = []
        for row in soup_table.find_all('tr'):
            
            col_set = []

            for td in row.find_all('td'):
                col_set.append(td.text.strip())

            row_set.append(col_set)
        
        dfs.append(pd.DataFrame(row_set))
    
    log.info('fully executed')

    return dfs
    


