import zlib
from model.tabela_hash import TabelaHash
from utilidades.validador_url import ValidadorUrl

class Encurtador:
    @staticmethod
    def encurtador(link_original: str, tabela: TabelaHash, host_base: str) -> str:
        #normaliza para garantir que tenha http/https no redirecionamento
        url_formatada = ValidadorUrl.normalizar_url(link_original)

        #gera um hash numerico(hashCode() e 0x7FFFFF)
        hash_gerado = str(zlib.adler32(url_formatada.encode('utf-8')) & 0x7fffffff)

        #salva na tabela hash
        tabela.links[hash_gerado] = url_formatada

        return f"{host_base}{hash_gerado}"

    @staticmethod
    def buscar_hash(hash_codigo: str, tabela: TabelaHash):
        return tabela.links.get(hash_codigo)

    @staticmethod
    def buscar_link_encurtado(link_encurtado: str, tabela: TabelaHash) -> str:
        dados_link = link_encurtado.strip().split("/")
        hash_obtido = dados_link[-1]

        resposta = tabela.links.get(hash_obtido)
        if resposta is None:
            return "Link encurtado não encontradoo"
        return resposta