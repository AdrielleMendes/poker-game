import unittest
from padroes.facade import PokerFacade


class TestPokerFacade(unittest.TestCase):
    def test_cadastrar_jogador_com_sucesso(self):
        facade = PokerFacade()
        resultado = facade.cadastrar_jogador(
            nome="Jogador 1",
            email= "jogador1@example.com",
            senha="senha123"
        )

        self.assertTrue(resultado["sucesso"])
        self.assertEqual(resultado["jogador"]["id"], 1)
        self.assertEqual(resultado["jogador"]["nome"], "Jogador 1")
        self.assertEqual(resultado["jogador"]["email"], "jogador1@example.com")
        self.assertEqual(len(facade.jogadores), 1) 

    def test_cadastrar_jogador_campos_obrigatorios_vazios(self):
        facade = PokerFacade()

        with self.assertRaises(ValueError):
            facade.cadastrar_jogador(nome="", email="jogador1@example.com", senha="senha123")

        with self.assertRaises(ValueError):
            facade.cadastrar_jogador(nome="Jogador ", email="", senha="senha123")

        with self.assertRaises(ValueError):
            facade.cadastrar_jogador(nome="Jogador", email="jogador1@example.com", senha="")

    def test_cadastrar_jogador_email_duplicado(self):
        facade = PokerFacade()
        facade.cadastrar_jogador(
            nome="Jogador 1", 
            email="repetido@example.com", 
            senha="senha123"
        )

        with self.assertRaises(ValueError):
            facade.cadastrar_jogador(
                nome="Jogador 2", 
                email="repetido@example.com",
                senha="senha456"
            )

    def test_listar_partidas_disponiveis(self):
        facade = PokerFacade()
        facade.partidas = [
            {"id": 1, "status": "aberta", "jogadores_ids": [101, 102], "limite_maximo": 6},
            {"id": 2, "status": "iniciada", "jogadores_ids": [103, 104, 105], "limite_maximo": 8},
            {"id": 3, "status": "aberta", "jogadores_ids": [106], "limite_maximo": 4},
        ]

        partidas_disponiveis = facade.listar_partidas_disponiveis()

        self.assertEqual(len(partidas_disponiveis), 2)
        self.assertEqual(partidas_disponiveis[0], {"id": 1, "quantidade_jogadores": 2, "limite_maximo": 6})
        self.assertEqual(partidas_disponiveis[1], {"id": 3, "quantidade_jogadores": 1, "limite_maximo": 4})

    def test_iniciar_partida_pela_fachada_e_distribui_cartas (self):
        partida = {"id": 1, "id_criador": 10, "status": "aberta"}
        chamou_callback = [] 

        facade = PokerFacade()
        resultado = facade.iniciar_partida(
            partida=partida,
            jogadores_ids=[10, 20],
            solicitante_id=10,
            on_iniciar=lambda id_partida: chamou_callback.append(id_partida),
        )

        self.assertTrue(resultado["sucesso"])
        self.assertEqual(resultado["idPartida"], 1)
        self.assertEqual(partida["status"], "iniciada")
        self.assertEqual(chamou_callback, [1])
        self.assertEqual(len(resultado["cartas"]["distribuicao"][10]), 2)
        self.assertEqual(len(resultado["cartas"]["distribuicao"][20]), 2)

    def test_fachada_bloqueia_solicitante_nao_criador(self):
        partida = {"id": 1, "id_criador": 10, "status": "aberta"}
        facade = PokerFacade()

        with self.assertRaises(PermissionError):
            facade.iniciar_partida(
                partida=partida,
                jogadores_ids=[10, 20],
                solicitante_id=20,
            )

        
                                           

if __name__ == "__main__":
    unittest.main()