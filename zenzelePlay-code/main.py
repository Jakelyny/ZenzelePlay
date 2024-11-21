import logging

logging.basicConfig(
    filename="output_log.txt",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("=== Início do log ===\n\n")



from interface import run_interface

if __name__ == "__main__":
    run_interface()




logging.info("\n\n=== Fim do log ===")

