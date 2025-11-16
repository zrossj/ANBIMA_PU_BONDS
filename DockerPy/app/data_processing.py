import pandas as pd
import re
import datetime as dt
import logging

log = logging.getLogger(__name__)




def data_processing(dfs: list, reference_date: str):

    log.info("method called.")
    assert len(dfs) == 2

    # CLEANING THE TABLE TO GET ONLY RELEVANT DATA;
    cols = ['codigo_selic', 'data_emissao', 'data_vencimento', 'tx_compra', 'tx_venda', 'tx_indicativa', 'pu','min_d0', 'max_d0', 'min_d1', 'max_d1']
    df = pd.DataFrame(columns = cols)
    
    for df_tmp in dfs:

        match = df_tmp[df_tmp[0] == 'Mínimo (D0)'].index
        df_tmp = df_tmp.iloc[match[0] + 1: , :]
        df_tmp = df_tmp.dropna(how = 'all', axis = 1)
        df_tmp.columns = cols
        drop_mask = df_tmp.codigo_selic.str.match('[0-9]+')
        df_tmp = df_tmp[drop_mask]
        df = pd.concat([df, df_tmp])

    
    # ADDING THE REFERENCE DATE PARAMETER
    df['reference_date'] = reference_date


    # DATETIME 
    cols_datetime = ['data_emissao', 'data_vencimento', 'reference_date']

    df[cols_datetime] = df[cols_datetime].map(lambda x: dt.datetime.strptime(x, '%d/%m/%Y'))

    # NUMERIC ; 
        ## float
    cols_numeric = ['tx_compra'	, 'tx_venda', 'tx_indicativa', 'pu', 'min_d0', 'max_d0', 'min_d1', 'max_d1']
    df[cols_numeric] = df[cols_numeric].map(lambda x: x.replace('.', '').replace(',', '.')).astype(float)

        ## int
    df['codigo_selic'] = df['codigo_selic'] .astype(int)

     
    log.info("fully executed.")

    return df