from padroes.template_partida import IniciarPartidaPadrao


class PokerFacade:
    def __init__(self, iniciar_partida_template: IniciarPartidaPadrao | None = None):
        self.iniciar_partida_template = iniciar_partida_template or IniciarPartidaPadrao()
        self.jogadores: list[dict] = []
        self.partidas: list[dict] = []

    def cadastrar_jogador(self, nome: str, email: str, senha: str):
        if not nome or not email or not senha:
            raise ValueError("Nome, email ou senha são obrigatorios.")

        for j in self.jogadores:
            if j["email"] == email:
                raise ValueError("Email já cadastrado")

        novo_jogador = {
            "id": len(self.jogadores) + 1,
            "nome": nome,
            "email": email,
            "senha": senha
        }

        self.jogadores.append(novo_jogador)
        return {"sucesso": True, "jogador": novo_jogador}

    def listar_partidas_disponiveis(self):
        partidas_abertas = []
        for p in self.partidas:
            if p.get("status") == "aberta":
                partidas_abertas.append({
                    "id": p.get("id"),
                    "quantidade_jogadores": len(p.get("jogadores_ids", [])),
                    "limite_maximo": p.get("limite_maximo", 8)
                })
        return partidas_abertas

    def iniciar_partida(
        self,
        partida: dict,
        jogadores_ids: list[int],
        solicitante_id: int,
        on_iniciar=None,
    ) -> dict:
        if on_iniciar is not None:
            self.iniciar_partida_template.on_iniciar = on_iniciar

        return self.iniciar_partida_template.executar(
            partida=partida,
            jogadores_ids=jogadores_ids,
            solicitante_id=solicitante_id,
        )