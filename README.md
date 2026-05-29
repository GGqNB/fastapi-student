
## Install

pip install -r requirements.txt


## Run

uvicorn src.main:app --reload

## Create migration
alembic revision --autogenerate -m "init" 

## Применить миграцию
alembic upgrade head   

## Поробуй запустить метод в swagger
## Запиши в dbeaver что-то в таблицу и выведи еще раз

## Далее по примеру разверни всю бд через sqlahemy и alembic(Как пример, сделал тикет)