from fastapi import FastAPI
import pandas as pd

# buat variabel
app = FastAPI() 

# buat endpoint -> for get data in main page ("hello")
@app.get('/')
def x():
    ''' Function yang akan memproses request dari get'''
    return {
        'massage': 'bukan aku ya an ?'
    }

@app.get('/data')
def datacsv():
    # baca csv
    df = pd.read_csv('indonesia_umkm_ecommerce_consumer_behavior_enriched_2026.csv')

    df = df.head(10)

    return{
        'data': df.to_dict(orient='records')
    }

@app.get('/data/{trx_id}')
def transaksi(trx_id: str):
            # 1. Baca data csv
        df = pd.read_csv("indonesia_umkm_ecommerce_consumer_behavior_enriched_2026.csv")

        # 2. Filter data
        df = df[ (df["transaksi_id"] == trx_id)]
        # df = df.query("transaksi_id ==" + trx_id)

        # 2.1 error handling -> ketika hasil filter kosong 
        if df.empty == True:
            raise HTTPException(status_code=404, detail="data tidak ditemukan")
        
        
        # dalam API menggunakan Raise untuk menampilkan pesan error

        # 3. Ubah dataframe -> json
        
    
        # 4. return jason
        return {
            "data": df.to_dict(orient='records')
        }


#jalanain sistem : fastapi dev