import pymongo
import certifi

# Cole sua string de conexão aqui (substitua a senha)
MONGO_URI = "mongodb+srv://eduardomonitorpc:monitorpc@cluster0.jyqhtos.mongodb.net/?appName=Cluster0"

def salvar_no_mongodb(uuid, hostname, cpu, gpu, ram, placa_mae, discos):
    """
    Envia as informações do PC para o MongoDB Atlas.
    Usa o UUID como chave primária (_id) para evitar duplicatas.
    """
    try:
        # tlsCAFile=certifi.where() previne erros de SSL em algumas redes
        client = pymongo.MongoClient(MONGO_URI, tlsCAFile=certifi.where())
        
        # Cria ou acessa o banco de dados e a coleção (tabela)
        db = client["HardwareMonitorDB"]
        collection = db["Dispositivos"]
        
        # Estrutura do documento que será salvo
        documento = {
            "nome_dispositivo": hostname,
            "cpu": cpu,
            "gpu": gpu,
            "ram": ram,
            "placa_mae": placa_mae,
            "armazenamento": discos
        }
        
        # O $set atualiza os dados, o upsert=True cria um novo se o _id não existir
        collection.update_one(
            {"_id": uuid}, 
            {"$set": documento},
            upsert=True
        )
        
        return True, "Dataset atualizado com sucesso no MongoDB!"
    except Exception as e:
        return False, f"Erro ao conectar ao MongoDB: {e}"
    finally:
        if 'client' in locals():
            client.close()