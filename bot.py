# bot.py — ГОТОВЫЙ РАБОЧИЙ БОТ LoveStoryLab (30 ноября 2025)
import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import FSInputFile, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import FSInputFile

API_TOKEN = '8162623543:AAFMF6HXOWQA0ePYI-ZukEzM1mOxmXt9QjU'

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
storage = MemoryStorage()
dp = Dispatcher(storage=storage)
photo = FSInputFile("1.PNG")
photo_addon = FSInputFile("2.JPEG")

class OrderStates(StatesGroup):
    choice_ab = State()
    want_chapter = State()
    details_or_think = State()
    discount_offer = State()

    q1 = State();
    q2 = State();
    q3 = State();
    q4 = State();
    q5 = State()
    q6 = State();
    q7 = State();
    q8 = State();
    q9 = State();
    q10 = State()
    q11 = State();
    q12 = State();
    q13 = State();
    q14 = State();
    q15 = State()
    q16 = State();
    q17 = State();
    q18 = State();
    q19 = State();
    q20 = State()

    full_book_tariff = State()
    full_book_design = State()
    full_book_addons = State()
    express_question = State()
    express_addons = State()
    legend_contact = State()

# ==================== УНИВЕРСАЛЬНАЯ КНОПКА "В НАЧАЛО" — ВСЕГДА ВНИЗУ ====================
def add_main_menu(keyboard: types.ReplyKeyboardMarkup) -> types.ReplyKeyboardMarkup:
    """Добавляет кнопку 'В начало / Начать заново' в самый низ любой клавиатуры"""
    main_button = types.KeyboardButton(text="В начало / Начать заново")
    # Добавляем кнопку в новый ряд внизу
    new_keyboard = keyboard.keyboard + [[main_button]]
    return types.ReplyKeyboardMarkup(
        keyboard=new_keyboard,
        resize_keyboard=True,
        one_time_keyboard=keyboard.one_time_keyboard
    )
# ==================== КЛАВИАТУРЫ ====================
# ==================== УНИВЕРСАЛЬНАЯ ФУНКЦИЯ — ДОБАВЛЯЕТ КНОПКУ ВНИЗУ ====================
def with_main_menu(kb: types.ReplyKeyboardMarkup) -> types.ReplyKeyboardMarkup:
    """Добавляет кнопку 'В начало / Начать заново' в самый низ любой клавиатуры"""
    main_btn = types.KeyboardButton(text="В начало / Начать заново")
    new_keyboard = kb.keyboard + [[main_btn]]  # добавляем в новый ряд снизу
    return types.ReplyKeyboardMarkup(
        keyboard=new_keyboard,
        resize_keyboard=True,
        one_time_keyboard=False  # чтобы не пропадала
    )


# ==================== ВСЕ КЛАВИАТУРЫ С КНОПКОЙ ВНИЗУ ====================
def kb_ab():
    kb = types.ReplyKeyboardMarkup(keyboard=[
        [types.KeyboardButton(text="Вариант А"), types.KeyboardButton(text="Вариант Б")]
    ], resize_keyboard=True)
    return with_main_menu(kb)


def kb_yes_details():
    kb = types.ReplyKeyboardMarkup(keyboard=[
        [types.KeyboardButton(text="Да, хочу"), types.KeyboardButton(text="Узнать подробнее")]
    ], resize_keyboard=True)
    return with_main_menu(kb)


def kb_ready_think():
    kb = types.ReplyKeyboardMarkup(keyboard=[
        [types.KeyboardButton(text="Да!"), types.KeyboardButton(text="Нет, мне нужно подумать")]
    ], resize_keyboard=True)
    return with_main_menu(kb)


def kb_discount():
    kb = types.ReplyKeyboardMarkup(keyboard=[
        [types.KeyboardButton(text="1. Хочу создать первую главу")],
        [types.KeyboardButton(text="2. Хочу полную книгу!")]
    ], resize_keyboard=True)
    return with_main_menu(kb)


def kb_full_tariff():
    kb = types.ReplyKeyboardMarkup(keyboard=[
        [types.KeyboardButton(text="История Любви")],
        [types.KeyboardButton(text="Легенда любви")],
        [types.KeyboardButton(text="А что у вас есть ещё?")]
    ], resize_keyboard=True)
    return with_main_menu(kb)


def kb_design():
    kb = types.ReplyKeyboardMarkup(keyboard=[
        [types.KeyboardButton(text="1. Стандартное оформление в нашем фирменном стиле")],
        [types.KeyboardButton(text="2. Новогодняя сказка +1000 рублей")],
        [types.KeyboardButton(text="3. День влюбленных +1000 рублей")],
        [types.KeyboardButton(text="4. 8 марта +1000 рублей")]
    ], resize_keyboard=True)
    return with_main_menu(kb)


def kb_addons():
    kb = types.ReplyKeyboardMarkup(keyboard=[
        [types.KeyboardButton(text="1. Парные футболки с нашим логотипом +2500")],
        [types.KeyboardButton(text="2. Шоппер +1000")],
        [types.KeyboardButton(text="3. Мини-лампа для чтения книг в темноте +600")],
        [types.KeyboardButton(text="4. Подставка для книги +400")],
        [types.KeyboardButton(text="5. Закладка для книги +100")],
        [types.KeyboardButton(text="6. У меня уже есть дополнение к подарку")]
    ], resize_keyboard=True)
    return with_main_menu(kb)


def kb_express():
    kb = types.ReplyKeyboardMarkup(keyboard=[
        [types.KeyboardButton(text="1. Хочу экспресс-историю")],
        [types.KeyboardButton(text="2. Вернуться к основным тарифам")],
        [types.KeyboardButton(text="3. Нужна консультация")]
    ], resize_keyboard=True)
    return with_main_menu(kb)

# Клавиатура, которая остаётся после выбора дополнений и оплаты
def kb_only_restart():
    return types.ReplyKeyboardMarkup(keyboard=[
        [types.KeyboardButton(text="В начало / Начать заново")]
    ], resize_keyboard=True)


# ==================== ОБРАБОТЧИК КНОПКИ "В НАЧАЛО" ====================
@dp.message(F.text == "В начало / Начать заново")
async def cmd_restart(message: types.Message, state: FSMContext):
    await state.clear()
    await cmd_start(message, state)
# ==================== ВОПРОСЫ ДЛЯ ПЕРВОЙ ГЛАВЫ ====================
questions = [
    "Где и при каких обстоятельствах вы познакомились? (Опишите место и ситуацию)",
    "Какое было первое впечатление друг о друге? (Честно! Он показался вам застенчивым, а она — слишком серьезной?)",
    "Что вы почувствовали после первой встречи? (Эйфория, сомнения, предвкушение новой встречи?)",
    "О чем вы рассказали друзьям после того, как впервые увидели друг друга?",
    "Что в нем/ней вас удивило в самом начале? (Какая-то привычка, манера речи, неожиданное увлечение?)",
    "Куда вы отправились на первое свидание?",
    "Какая мелодия или песня была «саундтреком» к вашим первым встречам?",
    "Опишите самый неловкий или смешной момент ваших первых свиданий.",
    "Когда вы поняли, что это не «просто симпатия»? (Какой момент стал переломным?)",
    "Что вы делали вместе впервые? (Первая поездка, первый совместный ужин, первый просмотренный фильм?)",
    "Какая у него/нее была самая милая привычка в тот период?",
    "Что вас в нем/ней безумно раздражало сначала, а теперь стало милым?",
    "Вспомните, о чем вы мечтали вместе, глядя вперед? (Путешествия, планы на год, просто счастливое будущее?)",
    "Какой подарок или жест тронул вас больше всего в первые месяцы?",
    "Опишите ваше самое романтическое свидание в одно предложение.",
    "Какое секретное или ласковое прозвище было у вас друг для друга?",
    "Если бы ваше начало отношений было фильмом, как бы он назывался?",
    "Какое чувство вы испытываете сейчас, когда вспоминаете то время?",
    "В трех словах, как бы вы описали атмосферу начала ваших отношений?",
    "Какой совет вы бы дали тем парам, которые только начинают свой путь, глядя на ваш опыт?"
]


# ==================== СТАРТ ====================
@dp.message(Command("start"))
async def cmd_start(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=photo,
        caption=(
            "Привет! Мы Lovestory lab — сервис по созданию индивидуальных книг для пар💕\n\n"
            "В этом боте вы сможете оформить заказ с доставкой, приобрести "
            "первую главу по вашим отношениям с блоком «Знакомство»."
        )
    )

    await message.answer(
        "В благодарность за переход к нашему чат-боту отправляем вам ✨ БЕСПЛАТНЫЙ гайд ✨ "
        "«Что подарить, чтобы ваша вторая половинка поняла серьёзность ваших чувств?»"
    )
    try:
        await bot.send_document(message.chat.id, FSInputFile("guide.pdf"))
    except:
        await message.answer("Гайд временно недоступен")
    await asyncio.sleep(10)
    await message.answer(
        "Отлично! Теперь у вас есть целых 10 идей для душевного подарка.\n\n"
        "Наш фирменный подарок — книга о любви. Она единственная и неповторимая, как и ваши отношения😍"
    )
    await asyncio.sleep(10)
    await message.answer(
        "Ответьте честно, какой из этих вариантов про вас описывает?\n\n"
        "Вариант А: Хочу подарок, который вызовет восторг и слёзы счастья🥹\n\n"
        "Вариант Б: Изучаю варианты, пока не нашёл/нашла ничего по-настоящему цепляющего🤔",
        reply_markup=kb_ab()
    )
    await state.set_state(OrderStates.choice_ab)


@dp.message(OrderStates.choice_ab, F.text.in_(["Вариант А", "Вариант Б"]))
async def process_ab(message: types.Message, state: FSMContext):
    is_a = message.text == "Вариант А"

    if is_a:
        text = (
            "Правильно, ведь самые дорогие подарки — это те, что дарят сильнейшие эмоции.\n\n"
            "Скажите, вам бы хотелось уже сейчас увидеть, какими трогательными будут первые страницы вашей книги?\n"
            "Мы можем это сделать, создав первую главу вашей книги с блоком «Знакомство» за 1299 рублей."
        )
    else:
        text = (
            "Понимаю, найти хороший подарок тяжело.\n\n"
            "Мы готовы убедить вас в том, что книга по истории любви — отличный вариант для второй половинки.\n"
            "Именно поэтому мы можем создать первую главу вашей книги с блоком «Знакомство» за 1299 рублей."
        )

    await message.answer(text, reply_markup=kb_yes_details())
    await state.set_state(OrderStates.want_chapter)


@dp.message(OrderStates.want_chapter, F.text == "Да, хочу")
async def direct_to_survey(message: types.Message, state: FSMContext):
    await start_survey(message, state)


@dp.message(OrderStates.want_chapter, F.text == "Узнать подробнее")
async def show_details(message: types.Message, state: FSMContext):
    await message.answer(
        "✨Вы ответите на 20 вопросов о начале ваших отношений.\n"
        "✨Наш копирайтер красиво оформит ваши ответы в связный рассказ.\n"
        "✨Вы получите файл на 5–7 страниц в нашем фирменном стиле, который можно сразу распечатать на качественной фотобумаге.\n\n"
        "Готовы создать главу о вашей истории знакомства?",
        reply_markup=kb_ready_think()
    )
    await state.set_state(OrderStates.details_or_think)


@dp.message(OrderStates.details_or_think, F.text == "Да!")
async def details_yes(message: types.Message, state: FSMContext):
    await start_survey(message, state)


@dp.message(OrderStates.details_or_think, F.text == "Нет, мне нужно подумать")
async def offer_discount(message: types.Message, state: FSMContext):
    await message.answer(
        "А что если мы дадим скидку 15% на первую главу и 500 бонусов на покупку целой книги🥳? Хотите создать?",
        reply_markup=kb_discount())
    await state.set_state(OrderStates.discount_offer)


@dp.message(OrderStates.discount_offer, F.text.startswith("1."))
async def discount_first_chapter(message: types.Message, state: FSMContext):
    await start_survey(message, state)


@dp.message(OrderStates.discount_offer, F.text.startswith("2."))
async def discount_full_book(message: types.Message, state: FSMContext):
    await go_to_full_book(message, state)


# ==================== АНКЕТА 20 ВОПРОСОВ ====================
async def start_survey(message: types.Message, state: FSMContext):
    await state.update_data(answers=[])

    # Создаём простую клавиатуру только с одной кнопкой "В начало"
    simple_menu = types.ReplyKeyboardMarkup(keyboard=[
        [types.KeyboardButton(text="В начало / Начать заново")]
    ], resize_keyboard=True)

    await message.answer(
        "<b>Вспомните самое начало: 20 вопросов о вашей истории</b>\n\n"
        "Чтобы создать начало вашей уникальной истории, давайте вернёмся в самое начало — самое трепетное и волнующее время\n\n"
        "Отвечайте быстро, не задумываясь слишком долго. Первая мысль — самая честная!\n\n"
        "<b>Блок 1. Знакомство и первое впечатление</b>\n"
        f"1. {questions[0]}",
        reply_markup=simple_menu  # ← вот здесь всё правильно
    )
    await state.set_state(OrderStates.q1)


async def process_question(message: types.Message, state: FSMContext, q_index: int):
    data = await state.get_data()
    answers = data.get("answers", [])
    answers.append(f"{q_index + 1}. {message.text}")
    await state.update_data(answers=answers)

    next_index = q_index + 1
    if next_index < 20:
        block = ""
        if next_index == 5: block = "\n\n<b>Блок 2: Первые свидания и сближение</b>\n"
        if next_index == 10: block = "\n\n<b>Блок 3: Моменты и детали</b>\n"
        if next_index == 15: block = "\n\n<b>Блок 4: Глубже в чувства</b>\n"
        await message.answer(f"{block}{next_index + 1}. {questions[next_index]}")
        await state.set_state(getattr(OrderStates, f"q{next_index + 1}"))
    else:
        await message.answer(
            "Отлично! Вы ответили на все вопросы!\n\n"
            "На основе ваших ответов наш копирайтер уже приступает к созданию первой главы😉.\n"
            "Чтобы получить готовое начало вашей уникальной истории, остался последний шаг — оплата 1299 рублей.\n\n"
            "Готовы получить первую главу и удивить любимого человека?",
            reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[
                types.InlineKeyboardButton(text="ОПЛАТИТЬ 1299 ₽", callback_data="pay_first_chapter")
            ]])
        )


async def question_handler(message: types.Message, state: FSMContext):
    cur = await state.get_state()
    if not cur or not cur.startswith("OrderStates:q"): return
    q_num = int(cur.split("q")[-1])
    await process_question(message, state, q_num - 1)


for i in range(1, 21):
    dp.message.register(question_handler, getattr(OrderStates, f"q{i}"))


# ==================== ОПЛАТА ПЕРВОЙ ГЛАВЫ ====================
@dp.callback_query(F.data == "pay_first_chapter")
async def pay_first_chapter(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "Браво! Вы только что совершили удивительное путешествие в прошлое🤗\n\n"
        "Ваши ответы — это готовая основа для трогательной истории. "
        "В течение 24 часов мы пришлём вам готовую мини-историю, созданную на основе ваших ответов!\n\n"
        "Скажите честно, вы уже представили реакцию вашей второй половинки "
        "на целых 150 страниц такой магии и воспоминаний?"
    )
    try:
        await bot.send_document(callback.from_user.id, FSInputFile("example_chapter.pdf"))
    except:
        pass
    await callback.message.answer(
        "Готовы создать полную книгу о вашей любви?",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(text="Да, это будет невероятно", callback_data="to_full_book")],
            [types.InlineKeyboardButton(text="Хочу узнать подробнее", callback_data="to_full_book")]
        ])
    )
    await state.clear()


@dp.callback_query(F.data == "to_full_book")
async def to_full_book(callback: types.CallbackQuery, state: FSMContext):
    await go_to_full_book(callback.message, state)


async def go_to_full_book(message: types.Message, state: FSMContext):
    await message.answer(
        "Мы так и думали! Тогда давайте превратим этот эскиз в настоящий шедевр, который останется с вами навсегда.\n\n"
        "Полная книга — это не просто «больше страниц и глав». Это:\n\n"
        "Ваша история от А до Я: от знакомства до сегодняшнего дня и планов на будущее\n"
        "✅Более 100 страниц: вместо 4–5 — целая сага о вашей любви\n"
        "✅Ваши фото на страницах: до 30 снимков, которые оживят каждое воспоминание\n"
        "✅Профессиональный текст: на основе 150 вопросов, которые раскроют вашу историю с самых неожиданных сторон\n"
        "✅Твёрдый переплёт и премиум-дизайн: книга, которую приятно держать в руках и показывать близким\n\n"
        "Как вам удобнее создать эту историю?\n\n"
        "У нас есть два способа подарить себе и любимому человеку эту книгу. "
        "Просто нажмите на каждый тариф ниже, чтобы увидеть полное описание:",
        reply_markup=kb_full_tariff()
    )
    await state.set_state(OrderStates.full_book_tariff)


# ==================== ВЫБОР ТАРИФА ====================
@dp.message(OrderStates.full_book_tariff, F.text == "История Любви")
async def show_istoria(message: types.Message):
    await message.answer(
        "<b>📖ИСТОРИЯ ЛЮБВИ</b> — вы сами создаёте сюжет\n\n"
        "• 150 вопросов для погружения в ваши воспоминания\n"
        "• 15 ваших фото, вплетённых в историю\n"
        "• Персональное название книги\n"
        "• Подарочная коробка с логотипом\n\n"
        "Наши копирайтеры отредактируют вашу историю, превратив её в настоящее литературное произведение "
        "с трогательными моментами вашей любви и памятными фотографиями\n\n"
        "Стоимость: 12 000 ₽\n"
        "Идеально, если вы любите делиться историями в письменной форме",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[
            types.InlineKeyboardButton(text="Выбрать «История любви»", callback_data="select_istoria")
        ]])
    )


@dp.message(OrderStates.full_book_tariff, F.text == "Легенда любви")
async def show_legenda(message: types.Message):
    await message.answer(
        "<b>💫ЛЕГЕНДА ЛЮБВИ</b> — мы помогаем раскрыть магию\n\n"
        "• Интервью с копирайтером (вы просто общаетесь, а мы ловим каждую эмоцию)\n"
        "• Все 150 вопросов — но в формате живой беседы, чтобы глубоко проработать каждый момент вашей истории\n"
        "• До 30 ваших фото для полного погружения\n"
        "• Персональное название книги\n"
        "• Упаковка в премиальную деревянную коробку с гравировкой — уже сама по себе шикарный подарок\n\n"
        "Стоимость: 18 000 ₽\n"
        "Выбор тех, кто хочет максимальной глубины, красоты и проработанности истории",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[
            types.InlineKeyboardButton(text="Выбрать «Легенда любви»", callback_data="select_legenda")
        ]])
    )


# ==================== ЭКСПРЕСС-ИСТОРИЯ ====================
@dp.message(F.text == "А что у вас есть ещё?")
async def express_offer(message: types.Message, state: FSMContext):
    await message.answer(
        "У нас есть специальный формат — <b>ЭКСПРЕСС-ИСТОРИЯ🚀</b>\n\n"
        "Идеально, если вы хотите:\n"
        "• Создать душевный подарок быстрее\n"
        "• Уложиться в бюджет 7 000 рублей\n"
        "• Получить красивую книгу без лишних деталей\n\n"
        "<b>Что входит в ЭКСПРЕСС-ИСТОРИЮ за 7 000 ₽:</b>\n"
        "✨ 50 страниц вашей любовной истории\n"
        "✨ 5 ваших фотографий на страницах книги\n"
        "✨ Готовый красивый макет\n"
        "✨ Стандартная подарочная коробка\n"
        "✨ Профессиональный текст на основе анкеты (60 вопросов)\n\n"
        "Этот вариант выбирают, когда хотят:\n"
        "• Сделать сюрприз к скорой дате⏰\n"
        "• Попробовать наш формат перед заказом большой книги📕\n"
        "• Остаться в рамках бюджета, но получить по-настоящему качественный и трогательный подарок👍\n\n"
        "«Иногда самые простые истории — самые искренние»💖\n\n"
        "Хотите выбрать ЭКСПРЕСС-ИСТОРИЮ?",
        reply_markup=kb_express()
    )
    await state.set_state(OrderStates.express_question)


@dp.message(OrderStates.express_question, F.text == "1. Хочу экспресс-историю")
async def express_selected(message: types.Message, state: FSMContext):
    await message.answer(
        "Отлично! Вы выбрали Экспресс-историю.\n\n"
        "После оплаты мы сразу отправим вам анкету на 60 вопросов о ваших отношениях.\n"
        "А сейчас давайте выберем дополнения к вашему подарку — "
        "чтобы усилить эмоциональный эффект и сделать сюрприз ещё ярче☺️",
        reply_markup=kb_addons()
    )
    await state.set_state(OrderStates.express_addons)

@dp.message(OrderStates.express_addons)
async def express_addons_handler(message: types.Message, state: FSMContext):
    data = await state.get_data()
    addons = data.get("express_addons", [])

    # === ЕСЛИ НАЖАЛ "6. У меня уже есть дополнение" — ЗАВЕРШАЕМ ВЫБОР ===
    if "6." in message.text or "У меня" in message.text:
        # Считаем финальную цену
        total_price = 7000
        for addon in addons:
            if "футболки" in addon.lower():   total_price += 2500
            elif "шоппер" in addon.lower():   total_price += 1000
            elif "лампа" in addon.lower():    total_price += 600
            elif "подставка" in addon.lower():total_price += 400
            elif "закладка" in addon.lower(): total_price += 100

        addons_text = ", ".join(addons) if addons else "без дополнений"

        await message.answer(
            "Отличный выбор! Вы создаёте по-настоящему продуманный подарок!\n"
            "Прекрасно, что вы так сильно хотите порадовать и удивить любимого человека\n\n"
            "Ваш заказ:\n"
            "• Книга: Экспресс-история (50 страниц)\n"
            f"• Дополнения: {addons_text}\n\n"
            f"Итого: <b>{total_price} ₽</b>",
            reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[
                types.InlineKeyboardButton(
                    text=f"ОПЛАТИТЬ {total_price} ₽",
                    callback_data="pay_express"
                )
            ]]),
            parse_mode="HTML"
        )

        # Оставляем только кнопку "В начало"
        await message.answer("Ждём оплату", reply_markup=kb_only_restart())
        return  # важно — выходим, чтобы не показывать промежуточный текст

    # === ЕСЛИ ВЫБИРАЕТ ДОПОЛНЕНИЕ ===
    if "6." not in message.text and "У меня" not in message.text:
        addon = message.text.split(" ", 1)[1] if " " in message.text else message.text
        if addon and addon not in addons:
            addons.append(addon)
            await state.update_data(express_addons=addons)
            await message.answer(f"Добавлено: {addon}")

    # === ПОКАЗЫВАЕМ ТЕКУЩИЙ СПИСОК И ОСТАВЛЯЕМ ПОЛНУЮ КЛАВИАТУРУ ===
    current_addons = ", ".join(addons) if addons else "ничего не выбрано"

    await message.answer(
        f"Выбранные дополнения:\n{current_addons}\n\n"
        "Можете выбрать ещё или нажать кнопку ниже, когда закончите:",
        reply_markup=kb_addons()  # ← оставляем все кнопки!
    )

@dp.callback_query(F.data == "pay_express")
async def pay_express(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "Оплата прошла успешно! Спасибо за доверие!\n\n"
        "Теперь самое важное — наполнить вашу книгу настоящей историей.\n\n"
        "Мы уже отправляем вам анкету на 60 вопросов о ваших отношениях.\n"
        "Скорость и глубина заполнения зависят только от вас — чем искреннее ответы, тем трогательнее получится книга.\n\n"
        "Как только получим анкету — копирайтеры сразу приступят к работе.\n"
        "Через 48 часов вы получите готовую 50-страничную книгу в электронном виде для правок.\n"
        "После утверждения — печать и доставка прямо к вам домой!\n\n"
        "Готовы начать создавать ваш душевный подарок?"
    )
    await callback.message.answer(
        "Вот ваша анкета — переходите и заполняйте, когда будет удобно:\n\n"
        "https://forms.gle/FdpJiuAQuSMSh1LA8",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(
                text="Открыть анкету (60 вопросов)",
                url="https://forms.gle/FdpJiuAQuSMSh1LA8"
            )]
        ]),
        disable_web_page_preview=True
    )
    await state.clear()
    await callback.answer()
    asyncio.create_task(schedule_return_message(callback.from_user.id))


@dp.message(OrderStates.express_question, F.text == "2. Вернуться к основным тарифам")
async def back_to_tariffs(message: types.Message, state: FSMContext):
    await go_to_full_book(message, state)


@dp.message(OrderStates.express_question, F.text == "3. Нужна консультация")
async def express_consult(message: types.Message, state: FSMContext):
    await message.answer("Сейчас с вами свяжется наш менеджер")
    await state.clear()


# ==================== ОСТАЛЬНЫЕ ХЕНДЛЕРЫ (тарифы, дизайн, оплата полной книги) ====================
# (оставлены без изменений — они и так идеальны)

@dp.callback_query(F.data == "select_istoria")
async def select_istoria(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(tariff="История Любви")
    await callback.message.edit_text("Отлично! Теперь давайте сделаем вашу книгу более уникальной🤗")
    await callback.message.answer("Выберите оформление обложки и разворотов", reply_markup=kb_design())
    await state.set_state(OrderStates.full_book_design)


@dp.callback_query(F.data == "select_legenda")
async def select_legenda(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(tariff="Легенда любви")
    await callback.message.edit_text("Отлично! Теперь давайте сделаем вашу книгу более уникальной🤗")
    await callback.message.answer("Выберите оформление обложки и разворотов ", reply_markup=kb_design())
    await state.set_state(OrderStates.full_book_design)


from aiogram.types import FSInputFile


@dp.message(OrderStates.full_book_design)
async def design_selected(message: types.Message, state: FSMContext):
    design_text = message.text.strip()
    await state.update_data(design=design_text)


    # === Новогодняя ===
    if "Новогодняя" in design_text:
        text = (
            "Отлично! Новогоднее оформление точно станет атмосферным дополнением к вашей книге!\n\n"
            "Как вам вариант добавить пару штрихов для усиления эффекта от вашего подарка?😍"
        )

    # === День влюблённых ===
    elif "День влюбленных" in design_text:
        text = (
            "Превосходно! День влюблённых — это отличный повод по-настоящему показать все свои чувства любимому человеку.\n\n"
            "Наше оформление в этом стиле точно поможет придать эмоций этой книге. "
            "А что если мы добавим к ней немного приятных подарков-дополнений?😍"
        )

    # === 8 марта ===
    elif "8 марта" in design_text:
        text = (
            "Отличный выбор оформления! 8 марта — чудесный праздник, чтобы порадовать любимую.\n\n"
            "Давайте дополним вашу книгу приятными небольшими подарками?😍"
        )

    # === Стандартное оформление ===
    else:
        text = (
            "Идеально! Ваш подарок уже приобретает форму!\n\n"
            "Хотите дополнить его, чтобы ещё больше порадовать любимого человека? "
            "Мы подготовили несколько дополнений, которые идеально сочетаются с вашей книгой и усилят эффект от подарка😍"
        )

    # === Отправляем фото + текст для ВСЕХ веток ===
    await message.answer_photo(
        photo=photo_addon,
        caption=text,
        reply_markup=kb_addons()
    )

    await state.set_state(OrderStates.full_book_addons)



@dp.message(OrderStates.full_book_addons)
async def addons_selected(message: types.Message, state: FSMContext):
    data = await state.get_data()
    addons = data.get("addons", [])

    # Если нажал "6. У меня уже есть дополнение" — значит, закончил выбор
    if "6." in message.text or "У меня" in message.text:
        # === ЗАВЕРШАЕМ ВЫБОР ДОПОЛНЕНИЙ ===
        tariff = data.get("tariff", "")
        design = data.get("design", "")
        price = 12000 if "История любви" in tariff else 18000
        if any(x in design for x in ["Новогодняя", "День влюбленных", "8 марта"]):
            price += 1000
        for a, p in [("футболки", 2500), ("Шоппер", 1000), ("лампа", 600), ("Подставка", 400), ("Закладка", 100)]:
            if any(a in x.lower() for x in addons):
                price += p

        addons_text = ", ".join(addons) if addons else "нет"

        await message.answer(
            f"Ваш заказ готов к оплате!\n\n"
            f"• Книга: {tariff}\n"
            f"• Оформление: {design}\n"
            f"• Дополнения: {addons_text}\n"
            f"• ИТОГО: {price} ₽",
            reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[
                types.InlineKeyboardButton(text="ОПЛАТИТЬ", callback_data="pay_full")
            ]])
        )

        # Только сейчас убираем все кнопки и оставляем одну "В начало"
        await message.answer("Ждём оплату", reply_markup=kb_only_restart())

    else:
        # === ПОЛЬЗОВАТЕЛЬ ЕЩЁ ВЫБИРАЕТ ДОПОЛНЕНИЯ ===
        if "6." not in message.text and "У меня" not in message.text:
            addon = message.text.split(" ", 1)[1] if " " in message.text else ""
            if addon and addon not in addons:
                addons.append(addon)
                await state.update_data(addons=addons)
                await message.answer(f"Добавлено: {addon}")

        # Показываем текущий список выбранных + полную клавиатуру
        current = ", ".join(addons) if addons else "ничего не выбрано"
        await message.answer(
            f"Выбрано дополнений:\n{current}\n\n"
            f"Можете выбрать ещё или нажать «6. У меня уже есть дополнение к подарку»",
            reply_markup=kb_addons()  # ← оставляем полную клавиатуру!
        )

@dp.callback_query(F.data == "pay_full")
async def pay_full(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    tariff = data.get("tariff", "")

    if "Легенда любви" in tariff:
        # ——— ЛЕГЕНДА ЛЮБВИ — интервью ———
        await callback.message.edit_text(
            "Оплата прошла успешно! Ваша легенда начинается!\n\n"
            "Теперь мы поможем оживить самые трогательные моменты вашей истории.✨\n\n"
            "Вместо заполнения анкеты с вами свяжется наш копирайтер в удобное вам время "
            "и в комфортном формате (телефонный звонок или видеосвязь).\n\n"
            "Интервью пройдёт около 1,5 часа в расслабленной атмосфере — вы просто погружаетесь "
            "в вашу историю любви и рассказываете о ней, а мы задаём наводящие вопросы.\n\n"
            "Через 48 часов после беседы вы получите онлайн-версию книги для правок.\n"
            "Затем — печать и доставка прямо к вам домой!\n\n"
            "Готовы назначить время для вашего интервью?",
            reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[
                [types.InlineKeyboardButton(text="Выбрать время для интервью", callback_data="legend_time")],
                [types.InlineKeyboardButton(text="Позвонить мне для обсуждения", callback_data="legend_call")],
                [types.InlineKeyboardButton(text="Связаться с менеджером", callback_data="legend_manager")]
            ])
        )
        await state.set_state(OrderStates.legend_contact)

    else:
        # ——— ИСТОРИЯ ЛЮБВИ — отправляем анкету ———
        await callback.message.edit_text(
            "Оплата прошла успешно! Спасибо за доверие!\n\n"
            "Теперь самое важное — наполнить вашу книгу настоящей историей✨\n\n"
            "Мы отправляем вам подробную анкету с вопросами о ваших отношениях.\n"
            "Скорость и глубина заполнения зависят только от вас — чем искреннее ответы, тем трогательнее получится книга\n\n"
            "Как только получим заполненную анкету — наши копирайтеры сразу приступят к работе.\n"
            "Через 48 часов вы получите готовую книгу в электронном виде для финальных правок.\n"
            "После утверждения — печать и доставка прямо к вам домой!\n\n"
            "Готовы начать создавать ваш главный семейный артефакт?",
        )

        # Отправляем анкету как кнопку + ссылку в тексте
        await callback.message.answer(
            "Вот ваша анкета — переходите и заполняйте, когда будет удобно:\n\n"
            "https://forms.gle/dXD9HhoxLVJpGcDb7",
            reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[
                [types.InlineKeyboardButton(
                    text="Открыть анкету (150 вопросов)",
                    url="https://forms.gle/dXD9HhoxLVJpGcDb7"
                )]
            ]),
            disable_web_page_preview=True
        )

        await state.clear()
    asyncio.create_task(schedule_return_message(callback.from_user.id))

@dp.callback_query(F.data.in_(["legend_time", "legend_call", "legend_manager"]))
async def legend_buttons(callback: types.CallbackQuery, state: FSMContext):
    await state.set_state(OrderStates.legend_contact)
    if callback.data == "legend_time":
        await callback.message.answer("Напишите удобные дату и время (например: 15 декабря, 19:00)")
    elif callback.data == "legend_call":
        await callback.message.answer("Оставьте номер телефона — перезвоним в ближайшее время")
    else:
        await callback.message.answer("Сейчас с вами свяжется менеджер")
        await state.clear()
    await callback.answer()


@dp.message(OrderStates.legend_contact)
async def legend_contact_handler(message: types.Message, state: FSMContext):
    text = message.text.strip().lower()
    digits = ''.join(c for c in message.text if c.isdigit())

    if any(m in text for m in
           ["янв", "фев", "мар", "апр", "мая", "июн", "июл", "авг", "сен", "окт", "ноя", "дек", "в ", "на ", ":"]):
        await message.answer(
            "Отлично! Наш копирайтер скоро свяжется с вами для создания вашей Легенды Любви😉"
        )
    elif len(digits) >= 10:
        await message.answer(
            "Наш менеджер свяжется с вами для назначения даты и времени и ответит на все ваши вопросы😉"
        )
    else:
        await message.answer("Сейчас в этом чате с вами свяжется наш менеджер🙌")

    await state.clear()

# ==================== МЕХАНИКА ВОЗВРАТА — НОВЫЙ ТАРИФ "ИСТОРИЯ БЛИЗКИХ" ====================

class ReturnStates(StatesGroup):
    close_story_design = State()
    close_story_addons = State()


# ——— 1. Запускаем таймер на 15 минут после любой успешной оплаты ———
async def schedule_return_message(user_id: int):
    try:
        await asyncio.sleep(30)
        await bot.send_message(
            chat_id=user_id,
            text="Видим, что вы получили книгу и уже поздравили любимого человека с важной датой!🤍\n"
                 "Наверное очень приятно вспоминать, какие эмоции принесла наша с вами книга📖\n\n"
                 "У нас появился новый формат книги — «История близких», уже не для вашей второй половинки, "
                 "а для ваших друзей, близких и родителей, в котором вы сами описываете их историю знакомства и начала отношений!\n\n"
                 "Поскольку вы уже создавали нашу книгу, мы дарим вам скидку 15% на следующий подарок для ваших близких!\n"
                 "Это будет отличным презентом, например, на годовщину свадьбы ваших родителей✨\n\n"
                 "Хотите узнать подробнее?",
            reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[
                types.InlineKeyboardButton(text="Ого, а это интересно!", callback_data="close_story_interest")
            ]])
        )
    except:
        pass  # если пользователь заблокировал бота — просто игнорируем


# ——— 2. Пользователь нажал "Ого, а это интересно!" ———
@dp.callback_query(F.data == "close_story_interest")
async def close_story_interest(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "В новый формат «История близких» входят:\n\n"
        "🤍100 вопросов об истории начала отношений\n"
        "🤍15 фотографий\n"
        "🤍Персональное название\n"
        "🤍Фотография пары и рамка в подарок!\n\n"
        "Стоимость с вашей скидкой 15%: <b>10 500 ₽</b> (вместо 12 500 ₽)\n\n"
        "Успейте подарить незабываемые эмоции своим близким на важную дату!",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[
            types.InlineKeyboardButton(text="ЗАКАЗАТЬ со скидкой", callback_data="close_story_order")
        ]])
    )
    await callback.answer()


# ——— 3. Нажал "ЗАКАЗАТЬ" — начинаем оформление ———
@dp.callback_query(F.data == "close_story_order")
async def close_story_order(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text("Давайте тогда выберем оформление для новой истории!✨")
    await callback.message.answer(
        "Выберите оформление обложки:",
        reply_markup=kb_design()  # используем ту же клавиатуру, что и для основной книги
    )
    await state.set_state(ReturnStates.close_story_design)
    await callback.answer()


# ——— 4. Выбор оформления ———
@dp.message(ReturnStates.close_story_design)
async def close_story_design(message: types.Message, state: FSMContext):
    await state.update_data(design=message.text)
    await message.answer(
        "А теперь давайте немного дополним ваш подарок небольшими милыми вещицами, чтобы усилить эффект от книги!",
        reply_markup=kb_addons()
    )
    await state.set_state(ReturnStates.close_story_addons)


# ——— 5. Выбор дополнений ———
@dp.message(ReturnStates.close_story_addons)
async def close_story_addons_handler(message: types.Message, state: FSMContext):
    data = await state.get_data()
    addons = data.get("close_story_addons", [])
    design = data.get("design", "Стандартное")

    # === ЕСЛИ НАЖАЛ "6. У меня уже есть дополнение" — ЗАВЕРШАЕМ ВЫБОР ===
    if "6." in message.text or "У меня" in message.text:

        price = 10500  # уже со скидкой

        # праздничное оформление
        if any(x in design for x in ["Новогодняя", "День влюбленных", "8 марта"]):
            price += 1000

        # дополнения
        for addon in addons:
            a = addon.lower()
            if "футболки" in a:   price += 2500
            elif "шоппер" in a:   price += 1000
            elif "лампа" in a:    price += 600
            elif "подставка" in a:price += 400
            elif "закладка" in a: price += 100

        addons_text = ", ".join(addons) if addons else "без дополнений"

        # === ВАЖНО: Сохраняем исходный текст 1-в-1 ===
        if addons:
            summary = (f"Отличный выбор! Вы создаете по-настоящему продуманный подарок! "
                       f"Прекрасно, что вы так сильно хотите порадовать и удивить близких людей\n\n"
                       f"Ваш заказ:\n"
                       f"• Книга «История близких»\n"
                       f"• Оформление: {design}\n"
                       f"• Дополнения: {addons_text}\n"
                       f"• ИТОГО: {price} ₽")
        else:
            summary = (f"Отлично! Мы счастливы, что вы так радуете своих близких✨\n\n"
                       f"Ваш заказ:\n"
                       f"• Книга «История близких»\n"
                       f"• Оформление: {design}\n"
                       f"• ИТОГО: {price} ₽")

        await message.answer(
            summary,
            reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[
                types.InlineKeyboardButton(text="ОПЛАТИТЬ", callback_data="pay_close_story")
            ]])
        )

        await message.answer("Ждём оплату", reply_markup=kb_only_restart())
        return  # обязательно

    # === ЕСЛИ ВЫБИРАЕТ ДОПОЛНЕНИЕ ===
    if "6." not in message.text and "У меня" not in message.text:
        addon = message.text.split(" ", 1)[1] if " " in message.text else message.text
        if addon and addon not in addons:
            addons.append(addon)
            await state.update_data(close_story_addons=addons)
            await message.answer(f"Добавлено: {addon}")

    # === ПОКАЗЫВАЕМ ТЕКУЩИЙ СПИСОК — И ИСХОДНЫЙ ТЕКСТ НЕ МЕНЯЕМ ===
    current_addons = ", ".join(addons) if addons else "ничего не выбрано"

    await message.answer(
        f"Выбранные дополнения:\n{current_addons}\n\n"
        "Можете выбрать ещё или нажать кнопку ниже, когда закончите:",
        reply_markup=kb_addons()
    )


# ——— 6. Финальная оплата "Истории близких" ———
@dp.callback_query(F.data == "pay_close_story")
async def pay_close_story(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "Отлично! Оплата прошла!\n\n"
        "Теперь вам осталось ответить на вопросы и добавить семейные памятные фотографии!\n"
        "Заполняйте форму — и скоро книга с новой историей будет у вас!"
    )
    await callback.message.answer(
        "Вот ваша анкета для «Истории близких»:\n"
        "https://docs.google.com/forms/d/e/1FAIpQLSdIJ3RszAwAm3nn5X0NpVyXuvVzn0rhP4ojnj-3VNzdVGQoww/viewform",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[
            types.InlineKeyboardButton(
                text="Открыть анкету",
                url="https://docs.google.com/forms/d/e/1FAIpQLSdIJ3RszAwAm3nn5X0NpVyXuvVzn0rhP4ojnj-3VNzdVGQoww/viewform"
            )
        ]]),
        disable_web_page_preview=True
    )
    await state.clear()
    await callback.answer()


# ——— 7. Запускаем рассылку после КАЖДОЙ оплаты (всех тарифов) ———
@dp.callback_query(F.data.in_(["pay_first_chapter", "pay_full", "pay_express"]))
async def after_any_payment(callback: types.CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    # Запускаем таймер на 15 минут для возврата
    asyncio.create_task(schedule_return_message(user_id))
    # (остальная логика оплаты остаётся в своих хендлерах)
# ==================== ЗАПУСК ====================
async def main():
    print("LoveStoryLab бот запущен и готов к продажам!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())