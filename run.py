import re
import requests

import urllib3

# Desativa o warning de requisições HTTPS inseguras
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def consultar_processo_trt(nm_processo):
    
    cookies = {
        '_ga': 'GA1.3.1437502757.1747414720',
        '_ga_3YLFSKW8XE': 'GS2.1.s1754675586$o6$g1$t1754675926$j60$l0$h0',
        'ASSINADOR_PJE': 'PJEOFFICE',
        'MO': 'PJEOFFICE',
        'access_token_1g': 'eyJraWQiOiJxaFRtWU9xYVZFNEFCRElVUkQ5Q3NvRlBCR25MaFotc0RVQzdtR2FzbjBVIiwiYWxnIjoiRVMyNTYifQ.eyJqdGkiOiI1MjQxMWU1NS1jZGIyLTRkODctODU3MC01NDk2M2ZjZWU0ZTYiLCJpc3MiOiJodHRwczovL3BqZS50cnQxMC5qdXMuYnIvcGplLXNlZ3VyYW5jYS8iLCJpYXQiOjE3NTU3NDA3MDcsInN1YiI6IjAyZTY2ZTBkLTQ1MjQtNDA3Zi04NzcwLTJhOTExZjc3ODk1My5jcHUiLCJleHAiOjE3NTU3NDQzMDcsInNpZ2xhU2lzdGVtYSI6IkNQVSIsImluc3RhbmNpYSI6MSwidGlwbyI6IlVTVUFSSU8iLCJpZCI6Mjc1Njg1LCJsb2dpbiI6IjAzNTY3MjQ2MTE5Iiwibm9tZSI6IlJFTlpPIEJPTklGQUNJTyBST0RSSUdVRVMgRklMSE8iLCJwZXJmaWwiOjM4OTI5LCJwYXBlbCI6eyJpZCI6MTAwNSwibm9tZSI6IkFkdm9nYWRvIiwiaWRlbnRpZmljYWRvciI6IkFEVk9HQURPIn0sInBhcGVsS3oiOnsiaWQiOjEwLCJub21lIjoiQWR2b2dhZG8iLCJpZGVudGlmaWNhZG9yIjoiQURWT0dBRE8ifSwibG9jYWxpemFjYW8iOnsiaWQiOjMzMzAxLCJkZXNjcmljYW8iOiJSRU5aTyBCT05JRkFDSU8gUk9EUklHVUVTIEZJTEhPICgwMzUuNjcyLjQ2MS0xOSkifSwibWV0b2RvQXV0ZW50aWNhY2FvIjoiQ0VSVElGSUNBRE8iLCJzaWQiOiJhMWZmYTU4MS03NmNkLTRiZmQtYmJiOC1mNWIyZjZjMmQ2YTgiLCJvcmlnZW0iOiJUUlQxMCJ9.xJ_I_V77Mmt1gphZovqtPtPKIb3wltORJS5BmndW2QBF5_5jZVR_UjXuqGLwEe6icJiUPRQ6veZ9qNFPse5RNQ',
        'sso_refresh_token': 'eyJhbGciOiJIUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICI4ZmViYjJiOS0zYmIzLTQzZmItYTMxMS0xMjJmMmNlODIwNGUifQ.eyJleHAiOjE3NTU3Njk1MTQsImlhdCI6MTc1NTc0MDcxNSwianRpIjoiNTUyMzQ1Y2UtZTUxNS00MzMxLThhMDEtNzU5MDRiODljNGRkIiwiaXNzIjoiaHR0cHM6Ly9zc28uY2xvdWQucGplLmp1cy5ici9hdXRoL3JlYWxtcy9wamUiLCJhdWQiOiJodHRwczovL3Nzby5jbG91ZC5wamUuanVzLmJyL2F1dGgvcmVhbG1zL3BqZSIsInN1YiI6Ijc0NGZmYTIwLWJiYzctNDZjZi1hMGY2LWY3Yzc3ODBiYjM4MiIsInR5cCI6IlJlZnJlc2giLCJhenAiOiJwamUtdHJ0MTAtMWciLCJzZXNzaW9uX3N0YXRlIjoiN2VjNDQyYTMtMmU5OS00OTE3LWFlMDQtMTAyOTQ3OGVmODIyIiwic2NvcGUiOiJvcGVuaWQgcHJvZmlsZSBlbWFpbCIsInNpZCI6IjdlYzQ0MmEzLTJlOTktNDkxNy1hZTA0LTEwMjk0NzhlZjgyMiJ9.ksLQpWzIl4lLXoGjVLNN90Kq-n5926J7nxdLRLIv50k',
        'access_token': 'eyJraWQiOiJxaFRtWU9xYVZFNEFCRElVUkQ5Q3NvRlBCR25MaFotc0RVQzdtR2FzbjBVIiwiYWxnIjoiRVMyNTYifQ.eyJqdGkiOiJhNjUwNmVjMi05NWNhLTQzYjItYmRmZC00NzU3MGFjOTk4NGUiLCJpc3MiOiJodHRwczovL3BqZS50cnQxMC5qdXMuYnIvcGplLXNlZ3VyYW5jYS8iLCJpYXQiOjE3NTU3NDA3MTUsInN1YiI6IjFjMGQwMmJiLTA0ZjMtNDdlMy1hMmFlLTQyZGNiZTY4ZmU4Yi5wamUiLCJleHAiOjE3NTU3NDQzMTUsInNpZ2xhU2lzdGVtYSI6IlBKRSIsImluc3RhbmNpYSI6MSwidGlwbyI6IlVTVUFSSU8iLCJpZCI6Mjc1Njg1LCJsb2dpbiI6IjAzNTY3MjQ2MTE5Iiwibm9tZSI6IlJFTlpPIEJPTklGQUNJTyBST0RSSUdVRVMgRklMSE8iLCJwZXJmaWwiOjM4OTI5LCJwYXBlbCI6eyJpZCI6MTAwNSwibm9tZSI6IkFkdm9nYWRvIiwiaWRlbnRpZmljYWRvciI6IkFEVk9HQURPIn0sInBhcGVsS3oiOnsiaWQiOjEwLCJub21lIjoiQWR2b2dhZG8iLCJpZGVudGlmaWNhZG9yIjoiQURWT0dBRE8ifSwibG9jYWxpemFjYW8iOnsiaWQiOjMzMzAxLCJkZXNjcmljYW8iOiJSRU5aTyBCT05JRkFDSU8gUk9EUklHVUVTIEZJTEhPICgwMzUuNjcyLjQ2MS0xOSkifSwibWV0b2RvQXV0ZW50aWNhY2FvIjoiQ0VSVElGSUNBRE8iLCJzaWQiOiI1NWIzNThlNi0zNTk0LTQ4MDktODk1ZC02ZTk2Zjk0OGQ4ZjIiLCJvcmlnZW0iOiJUUlQxMCIsInVzdWFyaW9VbmlmaWNhZG8iOnRydWUsIm90cFBlcnNpc3RpZG8iOmZhbHNlfQ',
        'access_token_footer': '93jiIjvyjEHz8pCfUimcTNoPZFckHrIJyu3V1pjAhvenIM4HpT67K9DZiP-_IChS_9fHHDDfZ695Iy2snx4mSw',
        'refresh_token': 'eyJraWQiOiJxaFRtWU9xYVZFNEFCRElVUkQ5Q3NvRlBCR25MaFotc0RVQzdtR2FzbjBVIiwiYWxnIjoiRVMyNTYifQ.eyJqdGkiOiJhYzdkODJkNi0yNTE0LTQ3NTEtODIzYy05NzE2OTUwYmQ2ZDAiLCJpc3MiOiJodHRwczovL3BqZS50cnQxMC5qdXMuYnIvcGplLXNlZ3VyYW5jYS8iLCJpYXQiOjE3NTU3NDA3MTUsInN1YiI6IjFjMGQwMmJiLTA0ZjMtNDdlMy1hMmFlLTQyZGNiZTY4ZmU4Yi5wamUiLCJleHAiOjE3NTU3ODM5MTUsInNpZ2xhU2lzdGVtYSI6IlBKRSIsImluc3RhbmNpYSI6MSwidGlwbyI6IlJFRlJFU0hfVE9LRU4iLCJsb2dpbiI6IjAzNTY3MjQ2MTE5IiwicGVyZmlsIjozODkyOSwic2lkIjoiNTViMzU4ZTYtMzU5NC00ODA5LTg5NWQtNmU5NmY5NDhkOGYyIiwibWV0b2RvQXV0ZW50aWNhY2FvIjoiQ0VSVElGSUNBRE8iLCJ1c3VhcmlvVW5pZmljYWRvIjp0cnVlLCJvcmlnZW0iOiJUUlQxMCJ9.rgXkEEue5FE2k-AsojzrgPP_YVvcQvk6S-MFGTyGCStNtPeEsdWrgDTi9Vc8QBSo_JQ4KXf3SiKg1myHOltgDQ',
        'Xsrf-Token': '9848C90223845A32B81195D08B633DB6A10B580C4086A9B8FCCFF3F68AD87A5FE11872AD692CB63F34A71E5E76C0F211D521',
    }

    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
        'authorization': 'Bearer eyJraWQiOiJxaFRtWU9xYVZFNEFCRElVUkQ5Q3NvRlBCR25MaFotc0RVQzdtR2FzbjBVIiwiYWxnIjoiRVMyNTYifQ.eyJqdGkiOiI1MjQxMWU1NS1jZGIyLTRkODctODU3MC01NDk2M2ZjZWU0ZTYiLCJpc3MiOiJodHRwczovL3BqZS50cnQxMC5qdXMuYnIvcGplLXNlZ3VyYW5jYS8iLCJpYXQiOjE3NTU3NDA3MDcsInN1YiI6IjAyZTY2ZTBkLTQ1MjQtNDA3Zi04NzcwLTJhOTExZjc3ODk1My5jcHUiLCJleHAiOjE3NTU3NDQzMDcsInNpZ2xhU2lzdGVtYSI6IkNQVSIsImluc3RhbmNpYSI6MSwidGlwbyI6IlVTVUFSSU8iLCJpZCI6Mjc1Njg1LCJsb2dpbiI6IjAzNTY3MjQ2MTE5Iiwibm9tZSI6IlJFTlpPIEJPTklGQUNJTyBST0RSSUdVRVMgRklMSE8iLCJwZXJmaWwiOjM4OTI5LCJwYXBlbCI6eyJpZCI6MTAwNSwibm9tZSI6IkFkdm9nYWRvIiwiaWRlbnRpZmljYWRvciI6IkFEVk9HQURPIn0sInBhcGVsS3oiOnsiaWQiOjEwLCJub21lIjoiQWR2b2dhZG8iLCJpZGVudGlmaWNhZG9yIjoiQURWT0dBRE8ifSwibG9jYWxpemFjYW8iOnsiaWQiOjMzMzAxLCJkZXNjcmljYW8iOiJSRU5aTyBCT05JRkFDSU8gUk9EUklHVUVTIEZJTEhPICgwMzUuNjcyLjQ2MS0xOSkifSwibWV0b2RvQXV0ZW50aWNhY2FvIjoiQ0VSVElGSUNBRE8iLCJzaWQiOiJhMWZmYTU4MS03NmNkLTRiZmQtYmJiOC1mNWIyZjZjMmQ2YTgiLCJvcmlnZW0iOiJUUlQxMCJ9.xJ_I_V77Mmt1gphZovqtPtPKIb3wltORJS5BmndW2QBF5_5jZVR_UjXuqGLwEe6icJiUPRQ6veZ9qNFPse5RNQ',
        'content-type': 'application/json',
        'priority': 'u=1, i',
        'referer': 'https://pje.trt10.jus.br/consultaprocessual/consulta-terceiros',
        'sec-ch-ua': '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"macOS"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
        'x-grau-instancia': '1',
        # 'cookie': '_ga=GA1.3.1437502757.1747414720; _ga_3YLFSKW8XE=GS2.1.s1754675586$o6$g1$t1754675926$j60$l0$h0; ASSINADOR_PJE=PJEOFFICE; MO=PJEOFFICE; access_token_1g=eyJraWQiOiJxaFRtWU9xYVZFNEFCRElVUkQ5Q3NvRlBCR25MaFotc0RVQzdtR2FzbjBVIiwiYWxnIjoiRVMyNTYifQ.eyJqdGkiOiI1MjQxMWU1NS1jZGIyLTRkODctODU3MC01NDk2M2ZjZWU0ZTYiLCJpc3MiOiJodHRwczovL3BqZS50cnQxMC5qdXMuYnIvcGplLXNlZ3VyYW5jYS8iLCJpYXQiOjE3NTU3NDA3MDcsInN1YiI6IjAyZTY2ZTBkLTQ1MjQtNDA3Zi04NzcwLTJhOTExZjc3ODk1My5jcHUiLCJleHAiOjE3NTU3NDQzMDcsInNpZ2xhU2lzdGVtYSI6IkNQVSIsImluc3RhbmNpYSI6MSwidGlwbyI6IlVTVUFSSU8iLCJpZCI6Mjc1Njg1LCJsb2dpbiI6IjAzNTY3MjQ2MTE5Iiwibm9tZSI6IlJFTlpPIEJPTklGQUNJTyBST0RSSUdVRVMgRklMSE8iLCJwZXJmaWwiOjM4OTI5LCJwYXBlbCI6eyJpZCI6MTAwNSwibm9tZSI6IkFkdm9nYWRvIiwiaWRlbnRpZmljYWRvciI6IkFEVk9HQURPIn0sInBhcGVsS3oiOnsiaWQiOjEwLCJub21lIjoiQWR2b2dhZG8iLCJpZGVudGlmaWNhZG9yIjoiQURWT0dBRE8ifSwibG9jYWxpemFjYW8iOnsiaWQiOjMzMzAxLCJkZXNjcmljYW8iOiJSRU5aTyBCT05JRkFDSU8gUk9EUklHVUVTIEZJTEhPICgwMzUuNjcyLjQ2MS0xOSkifSwibWV0b2RvQXV0ZW50aWNhY2FvIjoiQ0VSVElGSUNBRE8iLCJzaWQiOiJhMWZmYTU4MS03NmNkLTRiZmQtYmJiOC1mNWIyZjZjMmQ2YTgiLCJvcmlnZW0iOiJUUlQxMCJ9.xJ_I_V77Mmt1gphZovqtPtPKIb3wltORJS5BmndW2QBF5_5jZVR_UjXuqGLwEe6icJiUPRQ6veZ9qNFPse5RNQ; sso_refresh_token=eyJhbGciOiJIUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICI4ZmViYjJiOS0zYmIzLTQzZmItYTMxMS0xMjJmMmNlODIwNGUifQ.eyJleHAiOjE3NTU3Njk1MTQsImlhdCI6MTc1NTc0MDcxNSwianRpIjoiNTUyMzQ1Y2UtZTUxNS00MzMxLThhMDEtNzU5MDRiODljNGRkIiwiaXNzIjoiaHR0cHM6Ly9zc28uY2xvdWQucGplLmp1cy5ici9hdXRoL3JlYWxtcy9wamUiLCJhdWQiOiJodHRwczovL3Nzby5jbG91ZC5wamUuanVzLmJyL2F1dGgvcmVhbG1zL3BqZSIsInN1YiI6Ijc0NGZmYTIwLWJiYzctNDZjZi1hMGY2LWY3Yzc3ODBiYjM4MiIsInR5cCI6IlJlZnJlc2giLCJhenAiOiJwamUtdHJ0MTAtMWciLCJzZXNzaW9uX3N0YXRlIjoiN2VjNDQyYTMtMmU5OS00OTE3LWFlMDQtMTAyOTQ3OGVmODIyIiwic2NvcGUiOiJvcGVuaWQgcHJvZmlsZSBlbWFpbCIsInNpZCI6IjdlYzQ0MmEzLTJlOTktNDkxNy1hZTA0LTEwMjk0NzhlZjgyMiJ9.ksLQpWzIl4lLXoGjVLNN90Kq-n5926J7nxdLRLIv50k; access_token=eyJraWQiOiJxaFRtWU9xYVZFNEFCRElVUkQ5Q3NvRlBCR25MaFotc0RVQzdtR2FzbjBVIiwiYWxnIjoiRVMyNTYifQ.eyJqdGkiOiJhNjUwNmVjMi05NWNhLTQzYjItYmRmZC00NzU3MGFjOTk4NGUiLCJpc3MiOiJodHRwczovL3BqZS50cnQxMC5qdXMuYnIvcGplLXNlZ3VyYW5jYS8iLCJpYXQiOjE3NTU3NDA3MTUsInN1YiI6IjFjMGQwMmJiLTA0ZjMtNDdlMy1hMmFlLTQyZGNiZTY4ZmU4Yi5wamUiLCJleHAiOjE3NTU3NDQzMTUsInNpZ2xhU2lzdGVtYSI6IlBKRSIsImluc3RhbmNpYSI6MSwidGlwbyI6IlVTVUFSSU8iLCJpZCI6Mjc1Njg1LCJsb2dpbiI6IjAzNTY3MjQ2MTE5Iiwibm9tZSI6IlJFTlpPIEJPTklGQUNJTyBST0RSSUdVRVMgRklMSE8iLCJwZXJmaWwiOjM4OTI5LCJwYXBlbCI6eyJpZCI6MTAwNSwibm9tZSI6IkFkdm9nYWRvIiwiaWRlbnRpZmljYWRvciI6IkFEVk9HQURPIn0sInBhcGVsS3oiOnsiaWQiOjEwLCJub21lIjoiQWR2b2dhZG8iLCJpZGVudGlmaWNhZG9yIjoiQURWT0dBRE8ifSwibG9jYWxpemFjYW8iOnsiaWQiOjMzMzAxLCJkZXNjcmljYW8iOiJSRU5aTyBCT05JRkFDSU8gUk9EUklHVUVTIEZJTEhPICgwMzUuNjcyLjQ2MS0xOSkifSwibWV0b2RvQXV0ZW50aWNhY2FvIjoiQ0VSVElGSUNBRE8iLCJzaWQiOiI1NWIzNThlNi0zNTk0LTQ4MDktODk1ZC02ZTk2Zjk0OGQ4ZjIiLCJvcmlnZW0iOiJUUlQxMCIsInVzdWFyaW9VbmlmaWNhZG8iOnRydWUsIm90cFBlcnNpc3RpZG8iOmZhbHNlfQ; access_token_footer=93jiIjvyjEHz8pCfUimcTNoPZFckHrIJyu3V1pjAhvenIM4HpT67K9DZiP-_IChS_9fHHDDfZ695Iy2snx4mSw; refresh_token=eyJraWQiOiJxaFRtWU9xYVZFNEFCRElVUkQ5Q3NvRlBCR25MaFotc0RVQzdtR2FzbjBVIiwiYWxnIjoiRVMyNTYifQ.eyJqdGkiOiJhYzdkODJkNi0yNTE0LTQ3NTEtODIzYy05NzE2OTUwYmQ2ZDAiLCJpc3MiOiJodHRwczovL3BqZS50cnQxMC5qdXMuYnIvcGplLXNlZ3VyYW5jYS8iLCJpYXQiOjE3NTU3NDA3MTUsInN1YiI6IjFjMGQwMmJiLTA0ZjMtNDdlMy1hMmFlLTQyZGNiZTY4ZmU4Yi5wamUiLCJleHAiOjE3NTU3ODM5MTUsInNpZ2xhU2lzdGVtYSI6IlBKRSIsImluc3RhbmNpYSI6MSwidGlwbyI6IlJFRlJFU0hfVE9LRU4iLCJsb2dpbiI6IjAzNTY3MjQ2MTE5IiwicGVyZmlsIjozODkyOSwic2lkIjoiNTViMzU4ZTYtMzU5NC00ODA5LTg5NWQtNmU5NmY5NDhkOGYyIiwibWV0b2RvQXV0ZW50aWNhY2FvIjoiQ0VSVElGSUNBRE8iLCJ1c3VhcmlvVW5pZmljYWRvIjp0cnVlLCJvcmlnZW0iOiJUUlQxMCJ9.rgXkEEue5FE2k-AsojzrgPP_YVvcQvk6S-MFGTyGCStNtPeEsdWrgDTi9Vc8QBSo_JQ4KXf3SiKg1myHOltgDQ; Xsrf-Token=9848C90223845A32B81195D08B633DB6A10B580C4086A9B8FCCFF3F68AD87A5FE11872AD692CB63F34A71E5E76C0F211D521',
    }

    params = {
        'pagina': '1',
        'tamanhoPagina': '20',
        'ordenacaoColuna': 'undefined',
        'ordenacaoCrescente': 'undefined',
        'nrProcesso': nm_processo,
    }

    response = requests.get(
        'https://pje.trt10.jus.br/pje-consulta-api/api/processos/consultaterceiros',
        params=params,
        cookies=cookies,
        headers=headers,
        verify=False
    )

    return response


def calcular_dv(numero_base: int | str, ano: int | str, ramo: int | str,
                tribunal: int | str, orgao: int | str) -> int:
    """
    Calcula o DV (2 dígitos) do número CNJ usando módulo 97 (Res. CNJ 65/2008).

    numero_base: sequencial com até 7 dígitos (será zero-padded)
    ano: 4 dígitos
    ramo: 1 dígito (ex.: 5 = Justiça do Trabalho)
    tribunal: até 2 dígitos (ex.: 10 = TRT10)
    orgao: 4 dígitos (vara/órgão julgador)

    Retorna o DV como inteiro (0–98), geralmente 2 dígitos (formate com :02d).
    """
    nb = f"{int(numero_base):07d}"
    aa = f"{int(ano):04d}"
    jj = f"{int(ramo)}"
    tt = f"{int(tribunal):02d}"
    oo = f"{int(orgao):04d}"

    # concatena sem DV e acrescenta "00" como placeholder do DV
    n_sem_dv = f"{nb}{aa}{jj}{tt}{oo}00"
    resto = int(n_sem_dv) % 97
    dv = 98 - resto
    # por convenção, quando resultar 98, o DV vira 00; quando 97, DV = 01, etc.
    # a fórmula já atende isso; apenas garanta faixa 0–98:
    if dv == 98:
        dv = 0
    return dv


def montar_numero_cnj(numero_base: int | str, ano: int | str, ramo: int | str,
                      tribunal: int | str, orgao: int | str) -> str:
    """
    Retorna o número CNJ completo já formatado: NNNNNNN-DD.AAAA.J.TR.OOOO
    """
    dv = calcular_dv(numero_base, ano, ramo, tribunal, orgao)
    nb = f"{int(numero_base):07d}"
    aa = f"{int(ano):04d}"
    jj = f"{int(ramo)}"
    tt = f"{int(tribunal):02d}"
    oo = f"{int(orgao):04d}"
    return f"{nb}-{dv:02d}.{aa}.{jj}.{tt}.{oo}"






# --- Utilidades extras ---

_CNJ_RE = re.compile(
    r"^(?P<nb>\d{7})-(?P<dv>\d{2})\.(?P<aa>\d{4})\.(?P<jj>\d)\.(?P<tt>\d{2})\.(?P<oo>\d{4})$"
)

def validar_numero_cnj(numero_cnj: str) -> bool:
    """
    Valida um número CNJ completo conferindo o DV.
    """
    m = _CNJ_RE.match(numero_cnj)
    if not m:
        return False
    nb = m["nb"]; dv_informado = int(m["dv"]); aa = m["aa"]
    jj = m["jj"]; tt = m["tt"]; oo = m["oo"]
    dv_calc = calcular_dv(nb, aa, jj, tt, oo)
    return dv_informado == dv_calc


def proximos_na_sequencia(numero_cnj: str, delta: int = 5) -> list[str]:
    """
    Gera uma lista com 'delta' anteriores e 'delta' posteriores ao CNJ informado,
    recalculando DV a cada variação do sequencial.
    """
    m = _CNJ_RE.match(numero_cnj)
    if not m:
        raise ValueError("Número CNJ inválido")
    nb0 = int(m["nb"]); aa = m["aa"]; jj = m["jj"]; tt = m["tt"]; oo = m["oo"]
    out = []
    for n in range(nb0 - delta, nb0 + delta + 1):
        if n <= 0:
            continue
        out.append(montar_numero_cnj(n, aa, jj, tt, oo))
    return out


def salvar_em_txt(lista, nome_arquivo):
    with open(nome_arquivo, "a", encoding="utf-8") as f:
            f.write(lista + "\n")


# --- Exemplos de uso ---
if __name__ == "__main__":


    # --- Gerar sequência de CNJs do ano 2025 ---
    # Número base: 471, ano: 2025, ramo: 5 (JT), tribunal: 10 (TRT10), órgão: 14 (vara)

    #cnj_inicial = montar_numero_cnj(1125, 2025, 5, 10, 14)

    

    cnj_inicial = montar_numero_cnj(1430, 2025, 5, 10, 15)

    cnj_inicial = montar_numero_cnj(1125, 2025, 5, 10, 17)

    cnj_inicial = montar_numero_cnj(1125, 2025, 5, 10, 18)

    cnj_inicial = montar_numero_cnj(1125, 2025, 5, 10, 19)


    cnj_inicial = montar_numero_cnj(1125, 2025, 5, 10, 1)



    print(f"Iniciando por: {cnj_inicial}")

    seq = proximos_na_sequencia(cnj_inicial, delta=150)

    for s in seq:
        nm_processo = s.replace('-', '').replace('.', '')
        res = consultar_processo_trt(nm_processo)

        salvar_em_txt(nm_processo+'|'+res.text,'processos_encontrados.txt')
        print(len(res.text))
        #print(s, res.status_code, res.text)



    exit()

    # montar um CNJ completo
    print(montar_numero_cnj(471, 2017, 5, 10, 14))      # 0000471-77.2017.5.10.0014

    # validar um CNJ
    print(validar_numero_cnj("0000471-77.2017.5.10.0014"))  # True

    # gerar sequência (5 antes e 5 depois)
    seq = proximos_na_sequencia("0000471-77.2017.5.10.0014", delta=50)

    for s in seq:
        nm_processo = s.replace('-','').replace('.','')
        res = consultar_processo_trt(nm_processo)
        print(res.status_code, res.text)
