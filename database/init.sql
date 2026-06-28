-- ============================================================
-- CineMatch - Script de Inicialização do Banco de Dados
-- ============================================================

-- Tabela: usuario
CREATE TABLE IF NOT EXISTS usuario (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    senha VARCHAR(255) NOT NULL
);

-- Tabela: midia (filmes e séries)
CREATE TABLE IF NOT EXISTS midia (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(255) NOT NULL,
    tipo VARCHAR(10) NOT NULL CHECK (tipo IN ('FILME', 'SERIE')),
    genero VARCHAR(100) NOT NULL,
    ano INTEGER NOT NULL,
    sinopse TEXT,
    capa_url VARCHAR(500)
);

-- Tabela: avaliacao
CREATE TABLE IF NOT EXISTS avaliacao (
    id SERIAL PRIMARY KEY,
    nota INTEGER NOT NULL CHECK (nota >= 1 AND nota <= 5),
    comentario TEXT,
    usuario_id INTEGER NOT NULL REFERENCES usuario(id) ON DELETE CASCADE,
    midia_id INTEGER NOT NULL REFERENCES midia(id) ON DELETE CASCADE
);

-- Tabela: lista
CREATE TABLE IF NOT EXISTS lista (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    usuario_id INTEGER NOT NULL REFERENCES usuario(id) ON DELETE CASCADE
);

-- Tabela: lista_midia (relacionamento N:M)
CREATE TABLE IF NOT EXISTS lista_midia (
    lista_id INTEGER NOT NULL REFERENCES lista(id) ON DELETE CASCADE,
    midia_id INTEGER NOT NULL REFERENCES midia(id) ON DELETE CASCADE,
    PRIMARY KEY (lista_id, midia_id)
);

-- ============================================================
-- Dados Iniciais
-- ============================================================

INSERT INTO usuario (nome, email, senha) VALUES
('Admin', 'admin@cinematch.com', '123456'),
('João Silva', 'joao@email.com', '123456'),
('Maria Santos', 'maria@email.com', '123456')
ON CONFLICT DO NOTHING;

INSERT INTO midia (titulo, tipo, genero, ano, sinopse, capa_url) VALUES
('Interestelar', 'FILME', 'Ficção Científica', 2014,
 'Uma equipe de exploradores viaja através de um buraco de minhoca no espaço na tentativa de garantir a sobrevivência da humanidade.',
 'https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg'),
('Breaking Bad', 'SERIE', 'Drama', 2008,
 'Um professor de química diagnosticado com câncer se volta para a produção de metanfetamina para garantir o futuro da família.',
 'https://image.tmdb.org/t/p/w500/ggFHVNu6YYI5L9pCfOacjizRGt.jpg'),
('O Poderoso Chefão', 'FILME', 'Crime', 1972,
 'O patriarca de uma dinastia do crime organizado transfere o controle de seu império ao filho relutante.',
 'https://image.tmdb.org/t/p/w500/3bhkrj58Vtu7enYsRolD1fZdja1.jpg'),
('Stranger Things', 'SERIE', 'Ficção Científica', 2016,
 'Quando um garoto desaparece, a cidade descobre experimentos secretos e forças sobrenaturais.',
 'https://image.tmdb.org/t/p/w500/49WJfeN0moxb9IPfGn8AIqMGskD.jpg'),
('Matrix', 'FILME', 'Ação', 1999,
 'Um hacker descobre a verdadeira natureza de sua realidade e seu papel na guerra contra seus controladores.',
 'https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg'),
('Game of Thrones', 'SERIE', 'Fantasia', 2011,
 'Nobres famílias disputam o controle de Westeros enquanto uma antiga inimiga retorna.',
 'https://image.tmdb.org/t/p/w500/u3bZgnGQ9T01sWNhyveQz0wH0Hl.jpg'),
('Parasita', 'FILME', 'Drama', 2019,
 'A relação entre duas famílias, uma rica e uma pobre, chega a um ponto sem volta.',
 'https://image.tmdb.org/t/p/w500/7IiTTgloJzvGI1TAYymCfbfl3vT.jpg'),
('The Office', 'SERIE', 'Comédia', 2005,
 'Um mockumentary sobre o cotidiano de funcionários de uma filial de papelaria.',
 'https://image.tmdb.org/t/p/w500/qWnJzyZhyy74gjpSjIXWmuk0ifX.jpg')
ON CONFLICT DO NOTHING;

INSERT INTO avaliacao (nota, comentario, usuario_id, midia_id) VALUES
(5, 'Obra-prima absoluta!', 1, 1),
(4, 'Excelente série, atuações impecáveis.', 2, 2),
(5, 'Clássico atemporal.', 3, 3),
(4, 'Muito boa, cheia de mistérios.', 1, 4),
(5, 'Revolucionou o cinema de ação.', 2, 5),
(4, 'Roteiro complexo e envolvente.', 3, 6),
(5, 'Surpreendente do início ao fim.', 1, 7),
(5, 'Melhor comédia já feita.', 2, 8),
(4, 'Visual deslumbrante.', 3, 1),
(3, 'Boa, mas arrastada em alguns momentos.', 1, 6)
ON CONFLICT DO NOTHING;

INSERT INTO lista (nome, usuario_id) VALUES
('Favoritos', 1),
('Assistir Depois', 2),
('Maratona Ficção Científica', 1)
ON CONFLICT DO NOTHING;

INSERT INTO lista_midia (lista_id, midia_id) VALUES
(1, 1), (1, 5), (1, 7),
(2, 3), (2, 4),
(3, 1), (3, 4), (3, 5)
ON CONFLICT DO NOTHING;