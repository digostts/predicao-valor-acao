from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'ativo_sintetico.csv'
OUT = ROOT / 'outputs'
OUT.mkdir(exist_ok=True)


def main():
    df = pd.read_csv(DATA, parse_dates=['data']).sort_values('data')
    if df.empty or df[['data', 'fechamento']].isna().any().any() or (df['fechamento'] <= 0).any():
        raise ValueError('A série precisa conter datas e preços positivos.')
    df['retorno'] = df['fechamento'].pct_change()
    df['media_movel_10'] = df['fechamento'].rolling(10).mean()
    retornos = df['retorno'].dropna()
    media = float(retornos.mean())
    volatilidade = float(retornos.std(ddof=1))
    ultimo = float(df['fechamento'].iloc[-1])
    datas = pd.bdate_range(df['data'].iloc[-1] + pd.offsets.BDay(1), periods=20)
    cenarios = {'conservador': media-volatilidade, 'central': media, 'otimista': media+volatilidade}
    linhas=[]
    for nome,taxa in cenarios.items():
        valores=ultimo*(1+taxa)**np.arange(1,21)
        linhas.extend({'data':data,'cenario':nome,'valor_simulado':valor} for data,valor in zip(datas,valores))
    resultado=pd.DataFrame(linhas)
    resultado.to_csv(OUT/'cenarios_ativo.csv',index=False,float_format='%.4f')
    plt.figure(figsize=(10,5))
    plt.plot(df['data'],df['fechamento'],label='Histórico sintético')
    plt.plot(df['data'],df['media_movel_10'],label='Média móvel (10 períodos)')
    for nome in cenarios:
        parte=resultado[resultado['cenario']==nome]
        plt.plot(parte['data'],parte['valor_simulado'],'--',label=f'Cenário {nome}')
    plt.title('Simulação de cenários para ativo fictício'); plt.xlabel('Data'); plt.ylabel('Preço fictício')
    plt.legend(); plt.grid(alpha=.25); plt.tight_layout(); plt.savefig(OUT/'cenarios_ativo.png',dpi=150); plt.close()
    print(f'Retorno médio diário: {media:.5f} | Desvio-padrão: {volatilidade:.5f}')
    print(resultado.groupby('cenario').tail(1).to_string(index=False))

if __name__=='__main__': main()
