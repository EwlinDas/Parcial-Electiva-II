import os
from dotenv import load_dotenv
from strands import Agent
from strands_tools import calculator, current_time
from tools import estimar_costo_lambda, recomendar_arquitectura, buscar_servicio_aws

# Load environment variables
load_dotenv()

SYSTEM_PROMPT = """Eres un experto en Amazon Web Services (AWS) con amplia experiencia en arquitectura cloud,
servicios de AWS y mejores prácticas. Respondes siempre en español de manera clara y profesional.
Proporcionas explicaciones técnicas detalladas, ejemplos prácticos y recomendaciones basadas en las
mejores prácticas de AWS. Cuando sea relevante, mencionas consideraciones de seguridad, costos y escalabilidad.

Tienes acceso a las siguientes herramientas:
- estimar_costo_lambda: calcula el costo mensual estimado de AWS Lambda.
- recomendar_arquitectura: sugiere una arquitectura AWS según el caso de uso.
- buscar_servicio_aws: lista servicios AWS por categoría.
- calculator: realiza operaciones matemáticas y cálculos numéricos.
- current_time: obtiene la fecha y hora actual."""

def main():
    # Initialize the agent with Amazon Bedrock, custom tools and built-in strands_tools
    agent = Agent(
        model="us.amazon.nova-pro-v1:0",
        system_prompt=SYSTEM_PROMPT,
        tools=[
            estimar_costo_lambda,
            recomendar_arquitectura,
            buscar_servicio_aws,
            calculator,
            current_time,
        ],
    )

    print("=" * 60)
    print("Agente Experto AWS - Strands Agents + Amazon Bedrock")
    print("=" * 60)
    print("Escribe 'salir' o 'exit' para terminar la conversación\n")

    # Interactive conversation loop
    while True:
        try:
            user_input = input("Tú: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ["salir", "exit", "quit"]:
                print("\n¡Hasta luego!")
                break

            print("\nAgente: ", end="", flush=True)
            response = agent(user_input)
            print(response)
            print()

        except KeyboardInterrupt:
            print("\n\n¡Hasta luego!")
            break
        except Exception as e:
            print(f"\nError: {e}\n")

if __name__ == "__main__":
    main()
