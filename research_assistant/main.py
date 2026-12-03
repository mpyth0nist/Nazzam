from .llm import agent
from .services.pdf_exporter import export_pdf
def main():

    query = input('Enter your research topic: ')

    print('Processing your request may take several minutes... please wait.')
    answer = agent.run_agent(query)

    print('exporting your article..')

    export_pdf(answer, 'research_article.pdf')

    print('Your article is ready and saved.')

    
if __name__ == '__main__':
    main()



