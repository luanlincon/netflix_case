import pandas as pd
import os
import glob

# caminho para ler arquivos
folder_path = 'src\\data\\raw'

# lista todos os arquivos excel
excel_files = glob.glob(os.path.join(folder_path, '*.xlsx'))

if not excel_files:
    print('Nenhum arquivo encontrado.')
else:

    # tabela na memória para guardar conteúdo dos arquivos
    dfs = []

    for excel_file in excel_files:

        try:

            # leitura do arquivo excel
            df_temp = pd.read_excel(excel_file)

            # pegar nome do arquivo
            filename = os.path.basename(excel_file).lower()

            df_temp['filename'] = filename

            # criação de nova coluna 'location' para rastreabilidade de onde é o dado
            if 'brasil' in filename:
                df_temp['location'] = 'BR'
            elif 'france' in filename:
                df_temp['location'] = 'FR'
            elif 'italian' in filename:
                df_temp['location'] = 'IT'
                        
            # criação de nova coluna 'campaign' para rastrear qual é a campanha
            df_temp['campaign'] = df_temp['utm_link'].str.extract(r'utm_campaign=(.*)')

            # guardar dados tratados em um dataframe
            dfs.append(df_temp)
            

        except Exception as e:
            print(f'Erro ao ler arquivo {excel_file}: {e}')


if dfs:
    
    # concatena/junta todas as tabelas do dfs em uma única tabela
    result = pd.concat(dfs, ignore_index=True)

    # caminho de saída
    output_file = os.path.join('src', 'data', 'ready', 'clean.xlsx')

    # configura o motor de escrita
    writer = pd.ExcelWriter(output_file, engine='xlsxwriter')

    # leva os dados do resultado a serem escritos no motor excel configurado
    result.to_excel(writer, index='False')

    # salva o arquivo excel
    writer._save()

else:
    print('Nenhum dado para ser salvo.')