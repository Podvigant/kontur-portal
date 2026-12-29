"""Docker-only entrypoint.

The training server intentionally binds to 127.0.0.1 and verifies the original
Host/Origin. Inside a container that loopback address is unreachable through a
published port, so only the listening socket is moved to 0.0.0.0 here. The
server's request checks and the browser-visible address stay unchanged.
"""
import sys

import server


_original_init = server.PortalServer.__init__


def _init_for_container(self, address, db, web):
    host, port = address
    if host == "127.0.0.1":
        address = ("0.0.0.0", port)
    _original_init(self, address, db, web)


server.PortalServer.__init__ = _init_for_container


if __name__ == "__main__":
    try:
        server.main()
    except EOFError:
        print(
            "\nБаза портала ещё не создана. Один раз выполните интерактивный запуск:\n"
            "  docker compose run --rm -it portal\n"
            "Введите учебный пароль, дождитесь запуска сервера и остановите его (Ctrl+C).\n"
            "После этого запустите портал обычно:\n"
            "  docker compose up -d",
            file=sys.stderr,
        )
        raise SystemExit(2)
