import React, { useState, useEffect } from "react";
import "./App.css";

// Simula uma requisição à API
const fetchProcessosFromAPI = async () => {
  const rawData = `00010781220255100014|{"pagina":1,"tamanhoPagina":20,"qtdPaginas":1,"totalRegistros":1,"resultado":[{"id":781511,"numeroIdentificacaoJustica":510,"numero":"0001078-12.2025.5.10.0014","classe":"CumSen","orgaoJulgador":"22ª Vara do Trabalho de Brasília - DF","segredoJustica":false,"justicaGratuita":true,"distribuidoEm":"2025-08-06T15:03:05.49555","autuadoEm":"2025-08-06T15:03:05.513239","valorDaCausa":45324.05,"poloAtivo":[{"id":4058783,"idPessoa":974417,"nome":"DEBORA GOELZER FRAGA","login":"82347085115","tipo":"EXEQUENTE","documento":"823.470.851-15","tipoDocumento":"CPF","endereco":{"logradouro":"SHCGN 710 BLOCO A","numero":"305","bairro":"ASA NORTE","municipio":"BRASILIA","estado":"DF","cep":"70750-731"},"polo":"ATIVO","situacao":"ATIVO","representantes":[{"id":4058784,"idPessoa":308340,"nome":"CAROLINA CARVALHO NERY","login":"03630575102","tipo":"ADVOGADO","documento":"036.305.751-02","tipoDocumento":"CPF","endereco":{"logradouro":"QUADRA 10 CONJUNTO A CASA","numero":"7","bairro":"SOBRADINHO","municipio":"BRASILIA","estado":"DF","cep":"73005-101"},"polo":"ATIVO","situacao":"ATIVO","papeis":[{"id":1005,"nome":"Advogado","identificador":"advogado"}],"utilizaLoginSenha":true}],"utilizaLoginSenha":false}],"poloPassivo":[{"id":4058785,"idPessoa":126857,"nome":"R7 FACILITIES - MANUTENCAO E SERVICOS LTDA","login":"11162311000173","tipo":"EXECUTADO","documento":"11.162.311/0001-73","tipoDocumento":"CPJ","endereco":{"logradouro":"TRECHO SIA TRECHO 17 RUA 14","numero":"170","bairro":"ZONA INDUSTRIAL (GUARA)","municipio":"BRASILIA","estado":"DF","cep":"71200-240"},"polo":"PASSIVO","situacao":"ATIVO","utilizaLoginSenha":false}],"resumoPoloAtivo":"DEBORA GOELZER FRAGA","resumoPoloPassivo":"R7 FACILITIES - MANUTENCAO E SERVICOS LTDA","instancia":"PRIMEIRO_GRAU","juizoDigital":true}]}`;
  const jsonString = rawData.split("|")[1];
  const data = JSON.parse(jsonString);
  return data.resultado;
};

const App = () => {
  const [processos, setProcessos] = useState([]);
  const [filtro, setFiltro] = useState("");
  const [processoSelecionado, setProcessoSelecionado] = useState(null);
  const [blacklist, setBlacklist] = useState([]);

  useEffect(() => {
    const carregar = async () => {
      const dados = await fetchProcessosFromAPI();
      setProcessos(dados);
    };
    carregar();
  }, []);

  const adicionarNaBlacklist = (id) => {
    setBlacklist((prev) => [...prev, id]);
  };

  const removerProcesso = (id) => {
    setProcessos((prev) => prev.filter((p) => p.id !== id));
  };

  const filtrados = processos.filter((proc) =>
    proc.numero.toLowerCase().includes(filtro.toLowerCase())
  );

  return (
    <div className="container">
      <h1>Listagem de Processos</h1>

      <input
        className="filtro-input"
        placeholder="Filtrar por número do processo..."
        value={filtro}
        onChange={(e) => setFiltro(e.target.value)}
      />

      <div className="lista-processos">
        {filtrados.map((processo) => (
          <div
            key={processo.id}
            className={`item-processo ${
              blacklist.includes(processo.id) ? "blacklisted" : ""
            }`}
          >
            <p><strong>Número:</strong> {processo.numero}</p>
            <p><strong>Valor:</strong> R$ {processo.valorDaCausa.toLocaleString("pt-BR", { style: "currency", currency: "BRL" })}</p>
            <p><strong>Ativo:</strong> {processo.resumoPoloAtivo}</p>
            <p><strong>Passivo:</strong> {processo.resumoPoloPassivo}</p>

            <div className="botoes">
              <button onClick={() => setProcessoSelecionado(processo)}>🔍 Ver Detalhes</button>
              {!blacklist.includes(processo.id) && (
                <button onClick={() => adicionarNaBlacklist(processo.id)}>🚫 Blacklist</button>
              )}
              <button onClick={() => removerProcesso(processo.id)}>❌ Remover</button>
            </div>
          </div>
        ))}
      </div>

      {/* Modal */}
      {processoSelecionado && (
        <div className="modal-overlay" onClick={() => setProcessoSelecionado(null)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <button className="fechar" onClick={() => setProcessoSelecionado(null)}>×</button>
            <h2>Detalhes do Processo</h2>
            <p><strong>Número:</strong> {processoSelecionado.numero}</p>
            <p><strong>Classe:</strong> {processoSelecionado.classe}</p>
            <p><strong>Órgão Julgador:</strong> {processoSelecionado.orgaoJulgador}</p>
            <p><strong>Instância:</strong> {processoSelecionado.instancia}</p>
            <p><strong>Distribuído em:</strong> {new Date(processoSelecionado.distribuidoEm).toLocaleString()}</p>

            <h3>Polo Ativo</h3>
            {processoSelecionado.poloAtivo.map(p => (
              <div key={p.id}>
                <p><strong>Nome:</strong> {p.nome} ({p.tipo})</p>
              </div>
            ))}

            <h3>Polo Passivo</h3>
            {processoSelecionado.poloPassivo.map(p => (
              <div key={p.id}>
                <p><strong>Nome:</strong> {p.nome} ({p.tipo})</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default App;
