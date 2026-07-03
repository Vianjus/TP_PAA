# Compilador
CXX = g++

# Flags
CXXFLAGS = -std=c++17 -Wall -Wextra -O2

# Diretórios
SRC = src
INC = $(SRC)/headers
BIN = bin

# Executável
TARGET = $(BIN)/mochila

# Arquivos fonte
SOURCES = \
	$(SRC)/main.cpp \
	$(SRC)/commons.cpp \
	$(SRC)/dynamicProg.cpp \
	$(SRC)/backtracking.cpp \
	$(SRC)/branchBound.cpp

OBJECTS = $(SOURCES:.cpp=.o)

# -----------------------
# Compilação
# -----------------------

build: $(TARGET)

$(TARGET): $(OBJECTS)
	@mkdir -p $(BIN)
	$(CXX) $(CXXFLAGS) -I$(INC) $(OBJECTS) -o $(TARGET)

%.o: %.cpp
	$(CXX) $(CXXFLAGS) -I$(INC) -c $< -o $@

# -----------------------
# Execução
# -----------------------

run:
	./$(TARGET) $(word 2,$(MAKECMDGOALS)) $(word 3,$(MAKECMDGOALS))

# Permite argumentos extras após "make run"
%:
	@:

# -----------------------
# Limpeza
# -----------------------

clean:
	rm -rf $(BIN)
	find $(SRC) -name "*.o" -delete

rebuild: clean build

.PHONY: build run clean rebuild