from urllib.parse import urlparse

class ValidadorUrl:
    @staticmethod
    def normalizar_url(url_str: str) -> str:
        link = url_str.strip()
        if not link.startswith(("http://", "https://")):
            return f"https://{link}"
        return link

    @staticmethod
    def link_valido(url_str: str) -> bool:
        if not url_str or not url_str.strip():
            return False

        link = ValidadorUrl.normalizar_url(url_str)

        try:
            resultado = urlparse(link)
            host = resultado.netloc

            if not host or "." not in host:
                return False

            if host.startswith(".") or host.endswith("."):
                return False

            return True
        except Exception:
            return False
