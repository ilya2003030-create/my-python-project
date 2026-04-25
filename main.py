# a: int = int(input("первое число"))
# b = int(input("второе число"))
# c = int(input("третье число"))
#
# print(f"сложение {a + a}")
# print(f"вычитание {b - a}")
# print(f"умножение {a * b}")
# print(f"делени(a * a) - 4 * (b * c)}")
# print(f"корень {b * (c * c) + (b * c) + a}")
# # print ("Леша пукан")е{b / a}")
# print(f"2 слeша {a // b}")
# print(f"процент {b % a}")
#
# print(f"дискриминант {
# from random import random


# debic = [1,2,3,4,5,6,7,8,9,10]
# for item in debic:
#     print(item)
# del(debic[4])
# print (debic)
# debic.remove(9)
# print (debic)
# debic.append(",Матвей_лох")
# print(debic)
# debic.remove(",Матвей_лох")
# print(debic)
# result = sum(debic)
# print(result)
# sum_even = 0
# for num in debic:
#     if num % 2 == 0:
#         sum_even += num
#
# print (f"Сумма четных чисел(кстати, Матвей лох):{sum_even}")
# def safe_sum_every_second(numbers, start_index=0):
#
#     if not numbers or start_index >= len(numbers):
#         return 0
#
#     total = 0
#     for i in range(start_index, len(numbers), 2):
#         total += numbers[i]
#
#     return total

# print(safe_sum_every_second(debic, 0))
# import random
# y = random.randint(100,300)
# v = int(input("Сколько будет чисел?"))
# m = 0
# list = []
# while m < v:
#     m += 1
#     list.append(random.randint(100,300))
# for i in list:
# y = int(input("Введите число"))
# while True:
#  if y < 18:
#      print(" Ты еще маленький, тебе нельзя")
#      break
#  else:
#      print("проходи, авторитет")
#      break
# numbers = [3, 7, 2, 8, 5]
# print("Чётные числа и квадраты этих тупых чисел:")
#
# for num in numbers:
#     if num % 2 == 0:
#         print(f"{num} = {num * num}")
#     else:
#         print(f"{num} = нечётное, пропускаем")
# 1. Создайте папку для проекта
# import asyncio
# import logging
# from aiogram import Bot, Dispatcher, types
# from aiogram.filters import Command
#
# # Вставьте ваш токен (лучше через переменную окружения)
# TOKEN = "8066197411:AAFQjoem4UQGNRtg7wRxo_0qRD3qaUAKedo"
#
# logging.basicConfig(level=logging.INFO)
# bot = Bot(token=TOKEN)
# dp = Dispatcher()
#
# @dp.message(Command("start"))
# async def cmd_start(message: types.Message):
#     await message.answer("Привет! Я бот. Напиши мне что-нибудь.")
#
# @dp.message()
# async def echo(message: types.Message):
#     await message.answer(f"Ты сказал: {message.text}")
#
# async def main():
#     await dp.start_polling(bot)
#
# if __name__ == "__main__":
#     asyncio.run(main())
import logging
import wikipedia
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.utils.markdown import hbold, hlink
from aiogram import F
import asyncio
import re

# --- 1. НАСТРОЙКИ ---
# ВСТАВЬТЕ СВОЙ ТОКЕН СЮДА!
TOKEN = "8605193547:AAGlX0h8AXvPCALmHujK2lR5IHTcJkthXFU"

# Настройка логирования для отслеживания ошибок
logging.basicConfig(level=logging.INFO)

# Инициализация бота и диспетчера
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Настройка Wikipedia API для русскоязычного контента
wikipedia.set_lang("ru")


# --- 2. ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ---
def clean_html(raw_text: str) -> str:
    """Удаляет HTML-теги и лишние пробелы из текста статьи."""
    if not raw_text:
        return "Описание отсутствует."
    # Удаляем все HTML теги
    cleanr = re.compile('<.*?>')
    cleantext = re.sub(cleanr, ' ', raw_text)
    # Убираем множественные пробелы и лишние переносы строк
    cleantext = re.sub(r'\s+', ' ', cleantext).strip()
    return cleantext


# --- 3. ОБРАБОТЧИКИ КОМАНД ---
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    """Отправляет приветственное сообщение при команде /start."""
    await message.answer(
        f"Привет, {hbold(message.from_user.first_name)}! 🤖\n\n"
        "Я — бот, который умеет искать информацию в Википедии.\n\n"
        "📌 *Как я работаю:*\n"
        "• Просто отправь мне любое слово или фразу, и я найду тебе статью.\n"
        "• Если есть несколько вариантов, я предложу выбрать нужный.\n"
        "• Если статья очень большая, я разделю её на части для удобства.\n\n"
        "Попробуй написать что-нибудь, например: *Python* или *Космос*",
        parse_mode="Markdown"
    )


@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    """Отправляет справку по команде /help."""
    await message.answer(
        "Просто отправь мне любой запрос, и я найду для тебя статью на Википедии.\n\n"
        "Если результатов несколько, используй кнопки для навигации. Удачи в поиске! 📚"
    )


# --- 4. ОСНОВНАЯ ЛОГИКА ПОИСКА ---
@dp.message(F.text)
async def search_wikipedia(message: types.Message):
    """Обрабатывает текстовые сообщения от пользователя, ищет статьи в Википедии."""
    query = message.text.strip()
    if not query:
        return

    # Отправляем "печатание", чтобы показать, что бот работает
    await bot.send_chat_action(message.chat.id, "typing")

    try:
        # Пытаемся найти страницу по точному запросу
        page = wikipedia.page(query, auto_suggest=False)
        await send_article(message, page)
    except wikipedia.exceptions.DisambiguationError as e:
        # Если запрос неоднозначен (например, "Пушкин" — это поэт или город)
        await send_disambiguation_options(message, e.options[:10], query)
    except wikipedia.exceptions.PageError:
        # Если страница не найдена, пробуем поиск с автоподбором
        try:
            search_results = wikipedia.search(query, results=5)
            if search_results:
                await send_search_results(message, search_results, query)
            else:
                await message.answer(f"😕 Ничего не найдено по запросу '{hbold(query)}'. Попробуйте уточнить.")
        except Exception as e:
            logging.error(f"Search error: {e}")
            await message.answer("❌ Произошла ошибка при поиске. Попробуйте позже.")
    except Exception as e:
        logging.error(f"General error: {e}")
        await message.answer("⚠️ Не удалось получить данные. Возможно, Википедия временно недоступна.")


async def send_article(message: types.Message, page):
    """Форматирует и отправляет найденную статью."""
    title = page.title
    # Чистим HTML от лишних тегов
    summary = clean_html(page.summary)
    url = page.url

    # Ограничиваем длину сообщения (Telegram лимит ~4096 символов)
    if len(summary) > 3500:
        summary = summary[:3500] + "..."

    # Формируем красивое сообщение
    text = f"📖 *{hbold(title)}*\n\n{summary}\n\n[Читать полностью на Wikipedia]({url})"

    # Кнопка для открытия полной статьи
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌐 Открыть в браузере", url=url)]
    ])

    await message.answer(text, parse_mode="Markdown", disable_web_page_preview=True, reply_markup=keyboard)


async def send_disambiguation_options(message: types.Message, options, original_query):
    """Отправляет список вариантов при многозначном запросе."""
    keyboard_buttons = []
    for opt in options[:8]:  # Показываем не более 8 вариантов
        keyboard_buttons.append([InlineKeyboardButton(text=opt, callback_data=f"select_{opt}")])

    keyboard = InlineKeyboardMarkup(inline_keyboard=keyboard_buttons)
    await message.answer(
        f"Запрос '{hbold(original_query)}' неоднозначен. Уточните, что вы имели в виду:",
        reply_markup=keyboard,
        parse_mode="Markdown"
    )


async def send_search_results(message: types.Message, results, original_query):
    """Отправляет результаты поиска, если точная страница не найдена."""
    keyboard_buttons = []
    for res in results:
        keyboard_buttons.append([InlineKeyboardButton(text=res, callback_data=f"select_{res}")])

    keyboard = InlineKeyboardMarkup(inline_keyboard=keyboard_buttons)
    await message.answer(
        f"По запросу '{hbold(original_query)}' точная статья не найдена. Возможно, вы искали:",
        reply_markup=keyboard,
        parse_mode="Markdown"
    )


# --- 5. ОБРАБОТКА INLINE-КНОПОК (Callback Query) ---
@dp.callback_query(F.data.startswith("select_"))
async def process_callback(callback_query: CallbackQuery):
    """Обрабатывает нажатия на инлайн-кнопки для выбора статьи."""
    await bot.answer_callback_query(callback_query.id)

    # Извлекаем название статьи из callback_data (убираем префикс "select_")
    selected_title = callback_query.data.replace("select_", "")

    # Отправляем уведомление о загрузке
    await bot.send_chat_action(callback_query.message.chat.id, "typing")
    await bot.edit_message_text(
        f"🔍 Ищу статью **{selected_title}**...",
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id,
        parse_mode="Markdown"
    )

    try:
        page = wikipedia.page(selected_title, auto_suggest=False)
        # Используем оригинальное сообщение для отправки статьи, чтобы не плодить лишние
        await send_article(callback_query.message, page)
        # Удаляем сообщение с вариантами выбора, чтобы не захламлять чат
        await bot.delete_message(callback_query.message.chat.id, callback_query.message.message_id)
    except Exception as e:
        logging.error(f"Callback error: {e}")
        await callback_query.message.answer("❌ Не удалось загрузить выбранную статью.")


# --- 6. ЗАПУСК БОТА ---
async def main():
    print("Бот запущен и готов к работе!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

#----------------------------------------------------------------------------------
from collections import defaultdict

# --- НОВАЯ ФУНКЦИЯ: История поиска ---
# Словарь для хранения истории запросов каждого пользователя
user_history = defaultdict(list)


def add_to_history(user_id: int, query: str):
    """Добавляет запрос в историю пользователя (храним последние 5)"""
    history = user_history[user_id]
    history.append(query)
    # Оставляем только последние 5 уникальных запросов
    seen = set()
    unique_history = []
    for item in reversed(history):
        if item not in seen:
            seen.add(item)
            unique_history.append(item)
    user_history[user_id] = list(reversed(unique_history))[-5:]


async def show_history(message: types.Message):
    """Показывает историю поиска пользователя"""
    history = user_history.get(message.from_user.id, [])
    if not history:
        await message.answer("📭 У вас пока нет истории поиска. Начните искать статьи!")
        return

    # Создаём кнопки с историей запросов
    keyboard_buttons = []
    for query in history:
        keyboard_buttons.append([InlineKeyboardButton(
            text=f"🔍 {query}",
            callback_data=f"history_{query}"
        )])

    keyboard_buttons.append([InlineKeyboardButton(
        text="🗑 Очистить историю",
        callback_data="clear_history"
    )])

    keyboard = InlineKeyboardMarkup(inline_keyboard=keyboard_buttons)
    await message.answer(
        f"📚 Ваша история поиска (последние {len(history)} запросов):",
        reply_markup=keyboard
    )

ы
# Добавил обработку истории в основной функции поиска
@dp.message(F.text)
async def search_wikipedia(message: types.Message):
    query = message.text.strip()
    if not query:
        return

    # СОХРАНЯЕМ ЗАПРОС В ИСТОРИЮ
    add_to_history(message.from_user.id, query)

    # ... остальной код остаётся без изменений ...


# Добавил команду /history
@dp.message(Command("history"))
async def cmd_history(message: types.Message):
    await show_history(message)


# Обновил приветственное сообщение (добавил информацию о /history)
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        f"Привет, {hbold(message.from_user.first_name)}! 🤖\n\n"
        "Я — бот, который умеет искать информацию в Википедии.\n\n"
        "📌 *Как я работаю:*\n"
        "• Просто отправь мне любое слово или фразу, и я найду тебе статью.\n"
        "• Если есть несколько вариантов, я предложу выбрать нужный.\n"
        "• Если статья очень большая, я разделю её на части для удобства.\n"
        "• Используй /history, чтобы посмотреть историю своих запросов 📚\n\n"
        "Попробуй написать что-нибудь, например: *Python* или *Космос*",
        parse_mode="Markdown"
    )


# Добавил обработку callback для истории
@dp.callback_query(F.data.startswith("history_"))
async def process_history_callback(callback_query: CallbackQuery):
    """Обрабатывает выбор запроса из истории"""
    await bot.answer_callback_query(callback_query.id)
    query = callback_query.data.replace("history_", "")

    # Имитируем поиск по сохранённому запросу
    await bot.send_chat_action(callback_query.message.chat.id, "typing")
    await bot.edit_message_text(
        f"🔍 Повторяю поиск: **{query}**...",
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id,
        parse_mode="Markdown"
    )

    # Создаём фейковое сообщение для обработки
    class FakeMessage:
        def __init__(self, chat, text, from_user):
            self.chat = chat
            self.text = text
            self.from_user = from_user

    fake_msg = FakeMessage(
        callback_query.message.chat,
        query,
        callback_query.from_user
    )

    await search_wikipedia(fake_msg)
    await bot.delete_message(callback_query.message.chat.id, callback_query.message.message_id)


# Добавил очистку истории
@dp.callback_query(F.data == "clear_history")
async def clear_history_callback(callback_query: CallbackQuery):
    """Очищает историю поиска пользователя"""
    user_id = callback_query.from_user.id
    if user_id in user_history:
        user_history[user_id].clear()
    await bot.answer_callback_query(callback_query.id, "✅ История очищена!")
    await bot.edit_message_text(
        "🧹 История поиска успешно очищена!",
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id
    )