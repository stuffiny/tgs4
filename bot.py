from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
import asyncio
import json
import os
from datetime import datetime
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
class TopUpStates(StatesGroup):
    waiting_amount = State()

class SupportStates(StatesGroup):
    waiting_message = State()
    waiting_reply = State()

BOT_TOKEN = "8754304570:AAGLuXaarj7t8arwaPTjxARAPFVMAUQyuzY"
VPN_NAME = "Unlockme VPN"  
ALLOWED_COMMANDS = ["/s", "/start"]
AGREEMENT_URL = "https://t.me/stuffinydev"
CHANNEL_LINK = "https://t.me/stuffinydev"
CHANNEL_ID = "@stuffinydev"
SUPPORT_LINK = "https://t.me/stuffiny"
BOT_USERNAME = "unlockmevpnbot" 
STARS_RATE = 1.20  # Курс: 1₽ = 1.20 Stars
CRYPTO_BOT_TOKEN = "546120:AAPEXt3Ou9x4Rw1sl6paAF99EkJuImo4tzs"
ADMIN_IDS = [8122843073]  # ID администраторов
IOS_INSTRUCTION_URL = "https://telegra.ph/iOS-instruction"  # Ссылка на инструкцию iOS
ANDROID_INSTRUCTION_URL = "https://telegra.ph/Android-instruction"  # Ссылка на инструкцию Android
# Ссылки на приложения iOS
IOS_HAPP_URL = "https://apps.apple.com/ru/app/happ-proxy-utility-plus/id6746188973"
IOS_STREISAND_URL = "https://apps.apple.com/ru/app/streisand/id6450534064"
IOS_V2RAYTUN_URL = "https://apps.apple.com/ru/app/v2raytun/id6476628951"

# Ссылки на приложения Android
ANDROID_HAPP_URL = "https://play.google.com/store/apps/details?id=com.happproxy&pcampaignid=web_share&pli=1"
ANDROID_V2RAYTUN_URL = "https://play.google.com/store/apps/details?id=com.v2raytun.android&pcampaignid=web_share"

# Ссылки на видео-инструкции
VIDEO_INSTRUCTION_IOS = "https://youtube.com/ios-instruction"  # Замени на реальную ссылку
VIDEO_INSTRUCTION_ANDROID = "https://youtube.com/android-instruction"  # Замени на реальную ссылку
DB_FILE = "database.json"
EMOJI_LOCK = "6037249452824072506"  # 🔒
EMOJI_INFO = "5258503720928288433"  # ℹ️
EMOJI_FILE = "5258328383183396223"  # 📖
EMOJI_CHECK = "5870633910337015697"  # ✅
EMOJI_CROSS = "5870657884844462243"  # ❌
EMOJI_KEY = "6005570495603282482"  # 🔑
EMOJI_STAR = "5958376256788502078"  # ⭐️
EMOJI_WALLET = "5769126056262898415"  # 👛
EMOJI_PEOPLE = "5870772616305839506"  # 👥
EMOJI_PROFILE = "5870994129244131212"  # 👤
EMOJI_MONEY = "5904462880941545555"  # 💰
EMOJI_HEART = "5994453058656931434"  # ❤️
EMOJI_GLOBE = "5447410659077661506"  # 🌐
EMOJI_SUPPORT = "5444965061749644170"  # 👨‍💻
EMOJI_CANCEL = "5258318620722733379"  # ❌
EMOJI_EXCLAMATION = "5210952531676504517"  # ❗
EMOJI_STATS = "5258391025281408576"  # 📈
EMOJI_CALENDAR = "5890937706803894250"  # 📅
EMOJI_BACK = "5893192487324880883"  # ◁
EMOJI_DOWNLOAD = "5258336354642697821"  # ⬇️
EMOJI_PC = "5282843764451195532"  # 🖥
EMOJI_LIGHTNING = "5323761960829862762"  # ⚡️

def init_db():
    if not os.path.exists(DB_FILE):
        save_db({"users": {}})

def load_db():
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {"users": {}}

def save_db(data):
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_user(user_id: int):
    db = load_db()
    user_id_str = str(user_id)
    if user_id_str not in db["users"]:
        db["users"][user_id_str] = {"user_id": user_id, "registered_at": datetime.now().isoformat()}
        save_db(db)

def get_start_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="📖 Прочитать соглашение",
            url=AGREEMENT_URL,
            icon_custom_emoji_id=EMOJI_FILE
        )],
        [
            InlineKeyboardButton(
                text="Я согласен",
                callback_data="accept_agreement",
                icon_custom_emoji_id=EMOJI_CHECK,
                style="success"
            ),
            InlineKeyboardButton(
                text="Назад",
                callback_data="back",
                icon_custom_emoji_id=EMOJI_INFO
            )
        ]
    ])

def get_subscription_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="Подписаться на канал",
            url=CHANNEL_LINK
        )],
        [InlineKeyboardButton(
            text="Я подписался",
            callback_data="check_subscription",
            icon_custom_emoji_id=EMOJI_CHECK,
            style="success"
        )]
    ])

def get_trial_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="Да, хочу тестовый период (1 день)",
            callback_data="start_trial",
            style="success"
        )],
        [InlineKeyboardButton(
            text="Нет, отказаться",
            callback_data="decline_trial",
            style="danger"
        )],
        [InlineKeyboardButton(
            text="Купить подписку",
            callback_data="buy_subscription"
        )]
    ])
    
def get_profile_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="Реферальная система",
            callback_data="referral",
            icon_custom_emoji_id=EMOJI_PEOPLE
        )],
        [InlineKeyboardButton(
            text="Назад",
            callback_data="back_to_main",
            icon_custom_emoji_id=EMOJI_BACK
        )]
    ])
    
def get_balance_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="150₽",
                callback_data="topup_150",
                icon_custom_emoji_id=EMOJI_WALLET
            ),
            InlineKeyboardButton(
                text="300₽",
                callback_data="topup_300",
                icon_custom_emoji_id=EMOJI_WALLET
            )
        ],
        [
            InlineKeyboardButton(
                text="450₽",
                callback_data="topup_450",
                icon_custom_emoji_id=EMOJI_WALLET
            ),
            InlineKeyboardButton(
                text="900₽",
                callback_data="topup_900",
                icon_custom_emoji_id=EMOJI_WALLET
            )
        ],
        [
            InlineKeyboardButton(
                text="1500₽",
                callback_data="topup_1500",
                icon_custom_emoji_id=EMOJI_WALLET
            ),
            InlineKeyboardButton(
                text="Своя сумма",
                callback_data="topup_custom",
                icon_custom_emoji_id=EMOJI_WALLET
            )
        ],
        [InlineKeyboardButton(text="◁ Назад", callback_data="back_to_main")]
    ])

def get_payment_keyboard(amount):
    stars_amount = int(amount * STARS_RATE)
    
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text=f"Telegram Stars {stars_amount}⭐️",
            callback_data=f"pay_stars_{amount}"
        )],
        [InlineKeyboardButton(
            text="ЮКасса (Карта, СБП и др.)",
            callback_data=f"pay_yookassa_{amount}"
        )],
        [InlineKeyboardButton(
            text="Криптовалюта",
            callback_data=f"pay_crypto_soon_{amount}"
        )],
        [InlineKeyboardButton(text="◁ Назад", callback_data="add_balance")]
    ])
    
def get_referral_keyboard(ref_link):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="Поделиться ссылкой",
            url=f"https://t.me/share/url?url={ref_link}&text=Попробуй {VPN_NAME}!"
        )],
        [InlineKeyboardButton(
            text="Назад",
            callback_data="back_to_main",
            icon_custom_emoji_id=EMOJI_BACK
        )]
    ])
    
def get_ios_apps_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="Happ",
            url=IOS_HAPP_URL,
            style="success"
        )],
        [InlineKeyboardButton(
            text="Streisand",
            url=IOS_STREISAND_URL,
            style="primary"
        )],
        [InlineKeyboardButton(
            text="V2RayTun",
            url=IOS_V2RAYTUN_URL,
            style="primary"
        )],
        [InlineKeyboardButton(
            text="Видео-инструкция",
            url=VIDEO_INSTRUCTION_IOS,
            style="primary"
        )],
        [InlineKeyboardButton(
            text="Выбрать другую платформу",
            callback_data="instruction",
            style="primary"
        )],
        [InlineKeyboardButton(
            text="◁ Назад",
            callback_data="back_to_main"
        )]
    ])

def get_android_apps_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="Happ Proxy",
            url=ANDROID_HAPP_URL,
            style="success"
        )],
        [InlineKeyboardButton(
            text="V2RayTun",
            url=ANDROID_V2RAYTUN_URL,
            style="primary"
        )],
        [InlineKeyboardButton(
            text="Видео-инструкция",
            url=VIDEO_INSTRUCTION_ANDROID,
            style="primary"
        )],
        [InlineKeyboardButton(
            text="Выбрать другую платформу",
            callback_data="instruction",
            style="primary"
        )],
        [InlineKeyboardButton(
            text="◁ Назад",
            callback_data="back_to_main"
        )]
    ])
    
def get_problem_types_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="Проблемы с VPN",
            callback_data="problem_vpn"
        )],
        [InlineKeyboardButton(
            text="Проблемы с оплатой",
            callback_data="problem_payment"
        )],
        [InlineKeyboardButton(
            text="Проблемы с ботом",
            callback_data="problem_bot"
        )],
        [InlineKeyboardButton(
            text="Не прошла оплата",
            callback_data="problem_payment_failed"
        )],
        [InlineKeyboardButton(
            text="Другая проблема",
            callback_data="problem_other"
        )],
        [InlineKeyboardButton(text="◁ Назад", callback_data="back_to_main")]
    ])
    
def get_admin_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="Управление пользователями",
            callback_data="admin_users_manage",
            icon_custom_emoji_id=EMOJI_PEOPLE
        )],
        [InlineKeyboardButton(
            text="Финансы и балансы",
            callback_data="admin_finances",
            icon_custom_emoji_id=EMOJI_MONEY
        )],
        [InlineKeyboardButton(
            text="Управление подписками",
            callback_data="admin_subscriptions",
            icon_custom_emoji_id=EMOJI_KEY
        )],
        [InlineKeyboardButton(
            text="Статистика",
            callback_data="admin_stats",
            icon_custom_emoji_id=EMOJI_STATS
        )],
        [InlineKeyboardButton(
            text="Настройки бота",
            callback_data="admin_settings",
            icon_custom_emoji_id=EMOJI_INFO
        )],
        [InlineKeyboardButton(
            text="Обращения поддержки",
            callback_data="admin_support_tickets",
            icon_custom_emoji_id=EMOJI_SUPPORT
        )],
        [InlineKeyboardButton(
            text="Рассылка",
            callback_data="admin_broadcast",
            icon_custom_emoji_id=EMOJI_GLOBE
        )]
    ])

def get_trial_manage_keyboard():
    db = load_db()
    trial_enabled = db.get("settings", {}).get("trial_enabled", True)
    
    # Используем EMOJI_CHECK и EMOJI_CROSS для кнопок
    if trial_enabled:
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(
                text="Выключить тестовый период",
                callback_data="admin_trial_disable",
                icon_custom_emoji_id=EMOJI_CROSS
            )],
            [InlineKeyboardButton(
                text="Назад",
                callback_data="admin_back",
                icon_custom_emoji_id=EMOJI_BACK
            )]
        ])
    else:
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(
                text="Включить тестовый период",
                callback_data="admin_trial_enable",
                icon_custom_emoji_id=EMOJI_CHECK
            )],
            [InlineKeyboardButton(
                text="Назад",
                callback_data="admin_back",
                icon_custom_emoji_id=EMOJI_BACK
            )]
        ])

def get_apps_manage_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Happ", callback_data="admin_app_happ", icon_custom_emoji_id=EMOJI_DOWNLOAD)],
        [InlineKeyboardButton(text="Streisand", callback_data="admin_app_streisand", icon_custom_emoji_id=EMOJI_DOWNLOAD)],
        [InlineKeyboardButton(text="V2RayTun", callback_data="admin_app_v2raytun", icon_custom_emoji_id=EMOJI_DOWNLOAD)],
        [InlineKeyboardButton(text="Назад", callback_data="admin_back", icon_custom_emoji_id=EMOJI_BACK)]
    ])

def get_apps_manage_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="Happ",
            callback_data="admin_app_happ"
        )],
        [InlineKeyboardButton(
            text="Streisand",
            callback_data="admin_app_streisand"
        )],
        [InlineKeyboardButton(
            text="V2RayTun",
            callback_data="admin_app_v2raytun"
        )],
        [InlineKeyboardButton(
            text="◁ Назад",
            callback_data="admin_back"
        )]
    ])
    
def get_instruction_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="iOS",
                callback_data="instruction_ios",
                icon_custom_emoji_id=EMOJI_DOWNLOAD,
                style="primary"
            ),
            InlineKeyboardButton(
                text="Android",
                callback_data="instruction_android",
                icon_custom_emoji_id=EMOJI_DOWNLOAD,
                style="primary"
            )
        ],
        [
            InlineKeyboardButton(
                text="Другое",
                callback_data="instruction_other",
                icon_custom_emoji_id=EMOJI_PC,
                style="primary"
            ),
            InlineKeyboardButton(
                text="Инструкция по обходу",
                callback_data="instruction_bypass",
                icon_custom_emoji_id=EMOJI_FILE,
                style="primary"
            )
        ],
        [InlineKeyboardButton(
            text="◁ Назад",
            callback_data="back_to_main"
        )]
    ])
    
def get_main_menu_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="Купить ключ",
            callback_data="buy_key",
            icon_custom_emoji_id=EMOJI_KEY,
            style="success"
        )],
        [
            InlineKeyboardButton(
                text="Пополнить баланс",
                callback_data="add_balance",
                icon_custom_emoji_id=EMOJI_WALLET
            ),
            InlineKeyboardButton(
                text="Мои ключи",
                callback_data="my_keys",
                icon_custom_emoji_id=EMOJI_KEY
            )
        ],
        [
            InlineKeyboardButton(
                text="Инструкция",
                callback_data="instruction",
                icon_custom_emoji_id=EMOJI_FILE
            ),
          InlineKeyboardButton(
                text="Статус серверов",
                callback_data="server_status",
                icon_custom_emoji_id=EMOJI_STATS
            )  
        ],
        [
            InlineKeyboardButton(
                text="Пригласить друга",
                callback_data="referral",
                icon_custom_emoji_id=EMOJI_PEOPLE
            ),
            InlineKeyboardButton(
                text="Профиль",
                callback_data="profile",
                icon_custom_emoji_id=EMOJI_HEART
            )
        ],
        [InlineKeyboardButton(
            text="Наш канал",
            url=CHANNEL_LINK,
            icon_custom_emoji_id=EMOJI_GLOBE
        )],
        [
            InlineKeyboardButton(
                text="Юр. соглашение",
                url=AGREEMENT_URL,
                icon_custom_emoji_id=EMOJI_INFO
            ),
            InlineKeyboardButton(
                text="Поддержка",
                url=SUPPORT_LINK,
                icon_custom_emoji_id=EMOJI_SUPPORT
            )
        ],
        [
            InlineKeyboardButton(
                text="Сообщить о проблеме",
                callback_data="report_problem",
                icon_custom_emoji_id=EMOJI_CANCEL,
                style="danger"
            ),
            InlineKeyboardButton(
                text="О сервисе",
                callback_data="about",
                icon_custom_emoji_id=EMOJI_INFO
            )
        ]
    ])

bot = Bot(token=BOT_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

@dp.message(F.text.startswith('/'))
async def handle_commands(message: Message):
    command_parts = message.text.split()
    command = command_parts[0]
    
    # Обработка реферальных ссылок
    if command == "/start" and len(command_parts) > 1:
        ref_code = command_parts[1]
        if ref_code.startswith("REF"):
            referrer_id = ref_code.replace("REF", "")
            user_id = str(message.from_user.id)
            
            # Сохраняем реферера для нового пользователя
            db = load_db()
            if user_id not in db["users"]:
                add_user(message.from_user.id)
                db = load_db()
                db["users"][user_id]["referrer"] = referrer_id
                db["users"][user_id]["referral_status"] = "pending"  # waiting, pending, completed
                
                # Увеличиваем счетчик рефералов у реферера
                if referrer_id in db["users"]:
                    if "referrals" not in db["users"][referrer_id]:
                        db["users"][referrer_id]["referrals"] = []
                    db["users"][referrer_id]["referrals"].append(user_id)
                
                save_db(db)
        
        await cmd_start(message)
        return
    
    if command not in ALLOWED_COMMANDS:
        return

    # /s — вызывает админку
    if command == "/s":
        await admin_panel(message)
    
    # /start — вызывает главное меню (профиль, ключи, покупка)
    elif command == "/start":
        await cmd_start(message)

async def cmd_start(message: Message):
    user_id = message.from_user.id
    add_user(user_id)
    
    # Проверяем статус пользователя
    db = load_db()
    user_id_str = str(user_id)
    user_data = db["users"].get(user_id_str, {})
    
    # Если уже согласился и подписан - показываем главное меню
    if user_data.get("agreed") and user_data.get("subscribed"):
        # Проверяем актуальность подписки
        try:
            member = await bot.get_chat_member(CHANNEL_ID, user_id)
            if member.status in ['member', 'administrator', 'creator']:
                # Пользователь все еще подписан - показываем главное меню
                await message.answer(
                    f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> {VPN_NAME}</b>\n\n'
                    f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Выберите действие:',
                    parse_mode=ParseMode.HTML,
                    reply_markup=get_main_menu_keyboard()
                )
                return
            else:
                # Отписался от канала
                user_data["subscribed"] = False
                db["users"][user_id_str] = user_data
                save_db(db)
                
                await message.answer(
                    f'<b><tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Подписка отменена</b>\n\n'
                    f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Вы отписались от канала.\n'
                    f'Для продолжения использования {VPN_NAME} необходимо быть подписанным на наш канал.\n\n'
                    f'<tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Подпишитесь снова для доступа к сервису.',
                    parse_mode=ParseMode.HTML,
                    reply_markup=get_subscription_keyboard()
                )
                return
        except:
            pass
    
    # Показываем юридическое соглашение
    await message.answer(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🔒</tg-emoji> Юридическое соглашение</b>\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Перед использованием сервиса {VPN_NAME} необходимо ознакомиться\n'
        'и согласиться с нашими условиями использования.\n'
        'Нажмите "Прочитать соглашение" чтобы ознакомиться с полным текстом.',
        parse_mode=ParseMode.HTML,
        reply_markup=get_start_keyboard()
    )

@dp.callback_query(F.data == "accept_agreement")
async def accept_agreement(callback: CallbackQuery):
    db = load_db()
    user_id_str = str(callback.from_user.id)
    if user_id_str in db["users"]:
        db["users"][user_id_str]["agreed"] = True
        save_db(db)
    
    await callback.message.edit_text(
        '<b><tg-emoji emoji-id="6037249452824072506">🔒</tg-emoji> Подписка на канал обязательна!</b>\n\n'
        f'<tg-emoji emoji-id="5258503720928288433">ℹ️</tg-emoji> Для использования {VPN_NAME} необходимо быть подписанным на наш канал.\n\n'
        '<tg-emoji emoji-id="6037249452824072506">🔒</tg-emoji> <b>На канале вы найдете:</b>\n'
        '• <tg-emoji emoji-id="5258503720928288433">ℹ️</tg-emoji> Новости и обновления\n'
        '• <tg-emoji emoji-id="5258503720928288433">ℹ️</tg-emoji> Важные объявления\n'
        '• <tg-emoji emoji-id="5258503720928288433">ℹ️</tg-emoji> Советы по использованию VPN\n'
        '• <tg-emoji emoji-id="5258503720928288433">ℹ️</tg-emoji> Информацию о технических работах',
        parse_mode=ParseMode.HTML,
        reply_markup=get_subscription_keyboard()
    )
    await callback.answer()

@dp.callback_query(F.data == "back")
async def back_handler(callback: CallbackQuery):
    await callback.message.delete()
    await callback.answer()

@dp.callback_query(F.data == "check_subscription")
async def check_subscription(callback: CallbackQuery):
    user_id = callback.from_user.id
    
    try:
        # Проверяем статус подписки
        member = await bot.get_chat_member(CHANNEL_ID, user_id)
        
        # Список разрешенных статусов
        allowed_statuses = ['member', 'administrator', 'creator']
        
        if member.status in allowed_statuses:
            # Пользователь подписан
            db = load_db()
            user_id_str = str(user_id)
            if user_id_str in db["users"]:
                db["users"][user_id_str]["subscribed"] = True
                db["users"][user_id_str]["subscription_date"] = datetime.now().isoformat()
                save_db(db)
            
            await callback.message.edit_text(
                f'<b><tg-emoji emoji-id="6037249452824072506">🛡️</tg-emoji> Попробуйте {VPN_NAME} бесплатно!</b>\n\n'
                '<tg-emoji emoji-id="5958376256788502078">⭐️</tg-emoji> Мы предоставляем тестовый период на 3 дня чтобы вы могли оценить качество нашего сервиса.\n\n'
                '<b>В тестовый период включено:</b>\n'
                '<tg-emoji emoji-id="6005570495603282482">🔑</tg-emoji> • Основной VPN ключ\n'
                '<tg-emoji emoji-id="6005570495603282482">🔑</tg-emoji> • Обход белых списков\n'
                '<tg-emoji emoji-id="5870633910337015697">✅</tg-emoji> • Полный доступ ко всем функциям\n'
                '<tg-emoji emoji-id="5258503720928288433">ℹ️</tg-emoji> • 5 ГБ трафика для обхода белого списка\n\n'
                '<tg-emoji emoji-id="5258503720928288433">ℹ️</tg-emoji> Хотите попробовать бесплатно?',
                parse_mode=ParseMode.HTML,
                reply_markup=get_trial_keyboard()
            )
            await callback.answer("✅ Подписка подтверждена!", show_alert=False)
            
        elif member.status == 'left':
            # Пользователь покинул канал
            await callback.answer(
                "❌ Вы не подписаны на канал!\n\n"
                "Пожалуйста, подпишитесь на канал и повторите попытку.",
                show_alert=True
            )
            
        elif member.status == 'kicked':
            # Пользователь заблокирован в канале
            await callback.answer(
                "🚫 Вы заблокированы в канале!\n\n"
                "Обратитесь к администратору канала.",
                show_alert=True
            )
            
        else:
            # Другие статусы
            await callback.answer(
                "❌ Не удалось подтвердить подписку!\n\n"
                "Убедитесь, что вы подписаны на канал.",
                show_alert=True
            )
            
    except Exception as e:
        # Ошибка при проверке (например, бот не админ в канале или неверный ID канала)
        print(f"Ошибка проверки подписки: {e}")
        await callback.answer(
            "❌ Ошибка проверки подписки!\n\n"
            "Возможные причины:\n"
            "• Вы не подписаны на канал\n"
            "• Канал недоступен\n"
            "• Технические неполадки\n\n"
            "Попробуйте еще раз через несколько секунд.",
            show_alert=True
        )

@dp.callback_query(F.data == "start_trial")
async def start_trial(callback: CallbackQuery):
    # Проверяем включен ли тестовый период
    db = load_db()
    trial_enabled = db.get("settings", {}).get("trial_enabled", True)
    
    if not trial_enabled:
        await callback.answer(
            "❌ Тестовый период временно недоступен!\n\n"
            "Попробуйте позже или купите подписку.",
            show_alert=True
        )
        return
    
    # Проверяем использовал ли уже пользователь тестовый период
    user_id_str = str(callback.from_user.id)
    user_data = db["users"].get(user_id_str, {})
    
    if user_data.get("trial_used"):
        await callback.answer(
            "❌ Вы уже использовали тестовый период!",
            show_alert=True
        )
        return
    
    # Активируем тестовый период
    user_data["trial_used"] = True
    user_data["trial_activated_at"] = datetime.now().isoformat()
    db["users"][user_id_str] = user_data
    save_db(db)
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Тестовый период активирован!</b>\n\n'
        'Ваш тестовый период на 1 день успешно активирован.',
        parse_mode=ParseMode.HTML
    )
    await callback.answer()

@dp.callback_query(F.data == "decline_trial")
async def decline_trial(callback: CallbackQuery):
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="6037249452824072506">🛡️</tg-emoji> {VPN_NAME}</b>\n\n'
        '<tg-emoji emoji-id="5258503720928288433">ℹ️</tg-emoji> Вы отказались от тестового периода.\n\n'
        '<tg-emoji emoji-id="6037249452824072506">🛡️</tg-emoji> <b>Вы можете:</b>\n'
        '<tg-emoji emoji-id="6005570495603282482">🔑</tg-emoji> • Купить подписку на 30 дней\n'
        '<tg-emoji emoji-id="5904462880941545555">💰</tg-emoji> • Пополнить баланс\n'
        '<tg-emoji emoji-id="5870772616305839506">👥</tg-emoji> • Использовать реферальную систему\n\n'
        '<tg-emoji emoji-id="5258503720928288433">ℹ️</tg-emoji> Выберите действие:',
        parse_mode=ParseMode.HTML,
        reply_markup=get_main_menu_keyboard()
    )
    await callback.answer()

@dp.callback_query(F.data == "buy_subscription")
async def buy_subscription(callback: CallbackQuery):
    await callback.message.edit_text(
        '<b><tg-emoji emoji-id="5769126056262898415">👛</tg-emoji> Покупка подписки</b>\n\n'
        'Здесь будет информация о тарифах.',
        parse_mode=ParseMode.HTML
    )
    await callback.answer()
    
@dp.callback_query(F.data == "buy_key")
async def buy_key(callback: CallbackQuery):
    await callback.message.edit_text(
        '<b><tg-emoji emoji-id="6005570495603282482">🔑</tg-emoji> Покупка ключа</b>\n\n'
        'Здесь будет информация о тарифах.',
        parse_mode=ParseMode.HTML
    )
    await callback.answer()

@dp.callback_query(F.data == "add_balance")
async def add_balance(callback: CallbackQuery):
    db = load_db()
    user_data = db["users"].get(str(callback.from_user.id), {})
    balance = user_data.get("balance", 0)
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Баланс пользователя</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> <b>Текущий баланс:</b> {balance}₽\n\n'
        f'Выберите действие:',
        parse_mode=ParseMode.HTML,
        reply_markup=get_balance_keyboard()
    )
    await callback.answer()

@dp.callback_query(F.data == "my_keys")
async def my_keys(callback: CallbackQuery):
    await callback.message.edit_text(
        '<b><tg-emoji emoji-id="6005570495603282482">🔑</tg-emoji> Мои ключи</b>\n\n'
        'У вас пока нет активных ключей.',
        parse_mode=ParseMode.HTML
    )
    await callback.answer()

@dp.callback_query(F.data == "instruction")
async def instruction(callback: CallbackQuery):
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Инструкция по использованию VPN</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Выберите вашу платформу для получения подробной инструкции:\n\n'
        f'• <tg-emoji emoji-id="{EMOJI_DOWNLOAD}">⬇️</tg-emoji> iOS - iPhone, iPad\n'
        f'• <tg-emoji emoji-id="{EMOJI_DOWNLOAD}">⬇️</tg-emoji> Android - телефоны и планшеты\n'
        f'• <tg-emoji emoji-id="{EMOJI_KEY}">🔑</tg-emoji> Другое - Windows, macOS, Linux, TV\n'
        f'• <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Инструкция по обходу - как настроить и пользоваться обходом белых списков\n\n'
        f'Для каждой платформы доступны несколько приложений',
        parse_mode=ParseMode.HTML,
        reply_markup=get_instruction_keyboard()
    )
    await callback.answer()

@dp.callback_query(F.data == "server_status")
async def server_status(callback: CallbackQuery):
    from datetime import datetime
    
    current_time = datetime.now().strftime("%H:%M:%S")
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Состояние серверов {VPN_NAME}</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Данные обновлены: {current_time}\n'
        f'<tg-emoji emoji-id="{EMOJI_DOWNLOAD}">⬇️</tg-emoji> Источник: DEMO режим\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Следующая проверка через: 30 мин\n\n'
        f'<tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> <b>VPN сервера:</b>\n'
        f'🟢 🇫🇮 Финляндия (DEMO)\n'
        f'   <tg-emoji emoji-id="{EMOJI_LIGHTNING}">⚡</tg-emoji> Пинг: —\n'
        f'   <tg-emoji emoji-id="{EMOJI_STATS}">📈</tg-emoji> Качество: DEMO\n\n'
        f'🟢 🇩🇪 Германия (DEMO)\n'
        f'   <tg-emoji emoji-id="{EMOJI_LIGHTNING}">⚡</tg-emoji> Пинг: —\n'
        f'   <tg-emoji emoji-id="{EMOJI_STATS}">📈</tg-emoji> Качество: DEMO\n\n'
        f'🟢 🇵🇱 Польша (DEMO)\n'
        f'   <tg-emoji emoji-id="{EMOJI_LIGHTNING}">⚡</tg-emoji> Пинг: —\n'
        f'   <tg-emoji emoji-id="{EMOJI_STATS}">📈</tg-emoji> Качество: DEMO\n\n'
        f'🟢 🇺🇸 США (DEMO)\n'
        f'   <tg-emoji emoji-id="{EMOJI_LIGHTNING}">⚡</tg-emoji> Пинг: —\n'
        f'   <tg-emoji emoji-id="{EMOJI_STATS}">📈</tg-emoji> Качество: DEMO\n\n'
        f'🟢 🇳🇱 Нидерланды (DEMO)\n'
        f'   <tg-emoji emoji-id="{EMOJI_LIGHTNING}">⚡</tg-emoji> Пинг: —\n'
        f'   <tg-emoji emoji-id="{EMOJI_STATS}">📈</tg-emoji> Качество: DEMO\n\n'
        f'<tg-emoji emoji-id="{EMOJI_GLOBE}">🌐</tg-emoji> <b>Сервера обхода:</b>\n'
        f'🟢 🇷🇺 Обход белых списков (DEMO)\n'
        f'   <tg-emoji emoji-id="{EMOJI_LIGHTNING}">⚡</tg-emoji> Пинг: —\n'
        f'   <tg-emoji emoji-id="{EMOJI_STATS}">📈</tg-emoji> Качество: DEMO\n\n'
        f'<tg-emoji emoji-id="{EMOJI_STATS}">📈</tg-emoji> <b>Общая статистика:</b>\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Онлайн: DEMO режим\n'
        f'• <tg-emoji emoji-id="{EMOJI_STATS}">📈</tg-emoji> Uptime: —\n'
        f'• <tg-emoji emoji-id="{EMOJI_LIGHTNING}">⚡</tg-emoji> Средний пинг: —\n'
        f'• <tg-emoji emoji-id="{EMOJI_LOCK}">⚠️</tg-emoji> Средние потери: —\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Сеть: DEMO режим',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🔄 Обновить", callback_data="server_status")],
            [InlineKeyboardButton(text="◁ Назад", callback_data="back_to_main")]
        ])
    )
    await callback.answer()

@dp.callback_query(F.data == "referral")
async def referral(callback: CallbackQuery):
    user_id = callback.from_user.id
    ref_link = f"https://t.me/{BOT_USERNAME}?start=REF{user_id}"
    
    # Получаем статистику рефералов
    db = load_db()
    user_data = db["users"].get(str(user_id), {})
    referrals = user_data.get("referrals", [])
    
    total_referrals = len(referrals)
    pending_referrals = sum(1 for ref_id in referrals if db["users"].get(ref_id, {}).get("referral_status") == "pending")
    completed_referrals = sum(1 for ref_id in referrals if db["users"].get(ref_id, {}).get("referral_status") == "completed")
    earned = completed_referrals * 20  # 20₽ за каждого
    
    balance = user_data.get("balance", 0)
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Реферальная система {VPN_NAME}</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_PEOPLE}">👥</tg-emoji> Приглашайте друзей и получайте бонусы!\n\n'
        f'<tg-emoji emoji-id="{EMOJI_STAR}">⭐</tg-emoji> <b>За каждого друга:</b> 20₽ на баланс\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> <b>Ваша статистика:</b>\n'
        f'• <tg-emoji emoji-id="{EMOJI_PEOPLE}">👥</tg-emoji> Всего приглашено: {total_referrals}\n'
        f'• <tg-emoji emoji-id="{EMOJI_LOCK}">⚠️</tg-emoji> Ожидают покупки: {pending_referrals}\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Принесли бонус: {completed_referrals}\n'
        f'• <tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> Заработано: {earned}₽\n\n'
        f'<tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> <b>Ваша реферальная ссылка:</b>\n'
        f'<code>{ref_link}</code>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_FILE}">📖</tg-emoji> <b>Как это работает?</b>\n'
        f'1. <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Отправьте друзьям вашу ссылку\n'
        f'2. <tg-emoji emoji-id="{EMOJI_PEOPLE}">👥</tg-emoji> Друг переходит и регистрируется\n'
        f'3. <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> После его первой покупки вам +20₽\n'
        f'4. <tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> Баланс можно использовать для оплаты ключа\n\n'
        f'<tg-emoji emoji-id="{EMOJI_STAR}">⭐</tg-emoji> <b>Советы:</b>\n'
        f'• <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Разместите ссылку в соцсетях\n'
        f'• <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Отправьте друзьям в личку\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> 10 друзей = 200₽ на баланс!\n\n'
        f'<tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> <b>Текущий баланс:</b> {balance}₽',
        parse_mode=ParseMode.HTML,
        reply_markup=get_referral_keyboard(ref_link)
    )
    await callback.answer()

@dp.callback_query(F.data == "profile")
async def profile(callback: CallbackQuery):
    user_id = callback.from_user.id
    username = callback.from_user.username or "Не указан"
    first_name = callback.from_user.first_name or "Не указано"
    
    db = load_db()
    user_data = db["users"].get(str(user_id), {})
    
    balance = user_data.get("balance", 0)
    active_keys = user_data.get("active_keys", 0)
    referrals = len(user_data.get("referrals", []))
    
    reg_date = user_data.get("registered_at", "Неизвестно")
    if reg_date != "Неизвестно":
        reg_date = reg_date.replace("T", " ").split(".")[0]
    
    trial_status = user_data.get("trial_used", False)
    trial_text = f'<tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Использован' if trial_status else f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Не использован'
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Ваш профиль</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> <b>ID:</b> <code>{user_id}</code>\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> <b>Имя:</b> {first_name}\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> <b>Username:</b> @{username}\n'
        f'<tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> <b>Баланс:</b> {balance}₽\n\n'
        f'<tg-emoji emoji-id="{EMOJI_STATS}">📈</tg-emoji> <b>Статистика:</b>\n'
        f'  <tg-emoji emoji-id="{EMOJI_KEY}">🔑</tg-emoji> Активных ключей: {active_keys}\n'
        f'  <tg-emoji emoji-id="{EMOJI_PEOPLE}">👥</tg-emoji> Приглашено друзей: {referrals}\n'
        f'  <tg-emoji emoji-id="{EMOJI_CALENDAR}">📅</tg-emoji> Регистрация: {reg_date}\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> <b>Тестовый период:</b> {trial_text}',
        parse_mode=ParseMode.HTML,
        reply_markup=get_profile_keyboard()
    )
    await callback.answer()

@dp.callback_query(F.data == "report_problem")
async def report_problem(callback: CallbackQuery):
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Сообщить о проблеме</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_CANCEL}">❌</tg-emoji> Выберите тип проблемы:',
        parse_mode=ParseMode.HTML,
        reply_markup=get_problem_types_keyboard()
    )
    await callback.answer()

@dp.callback_query(F.data == "about")
async def about(callback: CallbackQuery):
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> {VPN_NAME} - О нашем сервисе</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_LOCK}">🔒</tg-emoji> <b>Безопасность и Анонимность</b>\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Современные протоколы шифрования\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Отсутствие логов активности\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Защита от утечек\n\n'
        f'<tg-emoji emoji-id="{EMOJI_LIGHTNING}">⚡</tg-emoji> <b>Высокая скорость</b>\n'
        f'• <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Сервера в разных странах\n'
        f'• <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Неограниченный трафик для VPN\n'
        f'  <tg-emoji emoji-id="{EMOJI_KEY}">🔑</tg-emoji> (Для обхода белого списка - 1 ключ - 15 ГБ трафика)\n'
        f'• <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Стабильное соединение\n'
        f'• <tg-emoji emoji-id="{EMOJI_DOWNLOAD}">⬇️</tg-emoji> Подключение подписки в 3-х приложениях\n'
        f'  (Happ, Streisand, V2RayTun)\n\n'
        f'<tg-emoji emoji-id="6037496202990194718">🔓</tg-emoji> <b>Доступ ко всему контенту</b>\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Обход географических блокировок\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Доступ к заблокированным сайтам\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Защита в публичных сетях Wi-Fi\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> <b>Простота использования</b>\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Легкая настройка за 2 минуты\n'
        f'• <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Поддержка почти всех устройств\n'
        f'• <tg-emoji emoji-id="{EMOJI_SUPPORT}">👨‍💻</tg-emoji> Круглосуточная техподдержка',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Назад", callback_data="back_to_main")]
        ])
    )
    await callback.answer()
    
@dp.callback_query(F.data == "view_agreement")
async def view_agreement(callback: CallbackQuery):
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Юридическое соглашение</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Перед использованием сервиса {VPN_NAME} необходимо ознакомиться\n'
        'и согласиться с нашими условиями использования.\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Нажмите "Прочитать соглашение" чтобы ознакомиться с полным текстом.',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(
                text="📖 Прочитать соглашение",
                url=AGREEMENT_URL,
                icon_custom_emoji_id=EMOJI_FILE
            )],
            [InlineKeyboardButton(text="◁ Назад", callback_data="back_to_main")]
        ])
    )
    await callback.answer()
    
@dp.callback_query(F.data.startswith("topup_"))
async def topup_amount(callback: CallbackQuery, state: FSMContext):
    amount_str = callback.data.replace("topup_", "")
    
    if amount_str == "custom":
        await callback.message.edit_text(
            f'<b><tg-emoji emoji-id="{EMOJI_WALLET}">👛</tg-emoji> Введите свою сумму</b>\n\n'
            f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Введите сумму пополнения в рублях (от 50₽ до 10000₽):',
            parse_mode=ParseMode.HTML,
            reply_markup=InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="◁ Отмена", callback_data="add_balance", style="danger")]
            ])
        )
        await state.set_state(TopUpStates.waiting_amount)
        await callback.answer()
        return
    
    amount = int(amount_str)
    stars_amount = int(amount * 1.26)
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Пополнение баланса</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> <b>Сумма:</b> {amount}₽\n\n'
        f'Выберите способ оплаты:',
        parse_mode=ParseMode.HTML,
        reply_markup=get_payment_keyboard(amount)
    )
    await callback.answer()

@dp.callback_query(F.data.startswith("pay_"))
async def process_payment(callback: CallbackQuery):
    payment_data = callback.data.replace("pay_", "")
    
    if payment_data == "crypto_soon":
        # Временно убираем криптооплату из Soon
        parts = callback.data.split("_")
        if len(parts) >= 3:
            amount = int(parts[2])
            await process_crypto_payment(callback, amount)
        return
    
    parts = payment_data.split("_")
    method = parts[0]
    amount = int(parts[1])
    
    if method == "stars":
        stars_amount = int(amount * STARS_RATE)
        
        # Создаем инвойс для Stars
        from aiogram.types import LabeledPrice
        
        await bot.send_invoice(
            chat_id=callback.from_user.id,
            title=f"Пополнение баланса {VPN_NAME}",
            description=f"Пополнение баланса на {amount}₽",
            payload=f"topup_{amount}_{callback.from_user.id}",
            provider_token="",  # Для Stars оставляем пустым
            currency="XTR",  # Telegram Stars
            prices=[LabeledPrice(label=f"Пополнение на {amount}₽", amount=stars_amount)]
        )
        await callback.answer("⭐️ Счет на оплату отправлен!")
        
    elif method == "yookassa":
        await callback.answer("💳 Оплата ЮКасса в разработке", show_alert=True)

async def process_crypto_payment(callback: CallbackQuery, amount: int):
    import aiohttp
    
    async with aiohttp.ClientSession() as session:
        url = "https://pay.send.tg/api/createInvoice"
        headers = {
            "Crypto-Pay-API-Token": CRYPTO_BOT_TOKEN
        }
        data = {
            "amount": amount,
            "currency_type": "fiat",
            "fiat": "RUB",
            "description": f"Пополнение баланса {VPN_NAME}",
            "payload": f"topup_{amount}_{callback.from_user.id}"
        }
        
        async with session.post(url, headers=headers, json=data) as resp:
            if resp.status == 200:
                result = await resp.json()
                if result.get("ok"):
                    invoice_url = result["result"]["pay_url"]
                    
                    await callback.message.edit_text(
                        f'<b><tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> Оплата криптовалютой</b>\n\n'
                        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Сумма: {amount}₽\n\n'
                        f'Нажмите кнопку ниже для оплаты:',
                        parse_mode=ParseMode.HTML,
                        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
                            [InlineKeyboardButton(text="💎 Оплатить криптовалютой", url=invoice_url)],
                            [InlineKeyboardButton(text="◁ Назад", callback_data="add_balance")]
                        ])
                    )
                    await callback.answer()
                else:
                    await callback.answer("❌ Ошибка создания счета", show_alert=True)
            else:
                await callback.answer("❌ Ошибка связи с платежной системой", show_alert=True)

# Обработчик успешной оплаты Stars
@dp.pre_checkout_query()
async def process_pre_checkout_query(pre_checkout_query):
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

@dp.message(F.successful_payment)
async def process_successful_payment(message: Message):
    payload = message.successful_payment.invoice_payload
    parts = payload.split("_")
    amount = int(parts[1])
    user_id = parts[2]
    
    # Начисляем баланс
    db = load_db()
    if user_id not in db["users"]:
        db["users"][user_id] = {}
    
    current_balance = db["users"][user_id].get("balance", 0)
    db["users"][user_id]["balance"] = current_balance + amount
    save_db(db)
    
    await message.answer(
        f'<b><tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Оплата успешна!</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> На ваш баланс зачислено: {amount}₽\n'
        f'<tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> Текущий баланс: {current_balance + amount}₽',
        parse_mode=ParseMode.HTML
    )
    
@dp.callback_query(F.data.startswith("problem_"))
async def select_problem_type(callback: CallbackQuery, state: FSMContext):
    problem_type = callback.data.replace("problem_", "")
    
    problem_names = {
        "vpn": "проблемой с VPN",
        "payment": "проблемой с оплатой",
        "bot": "проблемой с ботом",
        "payment_failed": "непрошедшей оплатой",
        "other": "другой проблемой"
    }
    
    problem_name = problem_names.get(problem_type, "проблемой")
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Опишите проблему с {problem_name}:</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> • Что именно не работает?\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> • Когда началась проблема?\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> • Что вы уже пробовали сделать?\n\n'
        f'<tg-emoji emoji-id="{EMOJI_CANCEL}">❌</tg-emoji> Опишите максимально подробно:',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(
                text="◁ Отмена",
                callback_data="report_problem",
                style="danger"
            )]
        ])
    )
    
    await state.update_data(problem_type=problem_type)
    await state.set_state(SupportStates.waiting_message)
    await callback.answer()

@dp.message(SupportStates.waiting_message)
async def process_support_message(message: Message, state: FSMContext):
    data = await state.get_data()
    problem_type = data.get("problem_type", "other")
    
    problem_names = {
        "vpn": "Проблема с VPN",
        "payment": "Проблема с оплатой",
        "bot": "Проблема с ботом",
        "payment_failed": "Не прошла оплата",
        "other": "Другая проблема"
    }
    
    user_id = message.from_user.id
    username = message.from_user.username or "Нет username"
    first_name = message.from_user.first_name or "Нет имени"
    
    # Сохраняем обращение в БД
    db = load_db()
    if "support_tickets" not in db:
        db["support_tickets"] = {}
    
    ticket_id = len(db["support_tickets"]) + 1
    db["support_tickets"][str(ticket_id)] = {
        "user_id": user_id,
        "username": username,
        "first_name": first_name,
        "problem_type": problem_type,
        "message": message.text,
        "created_at": datetime.now().isoformat(),
        "status": "open"
    }
    save_db(db)
    
    # Отправляем уведомление админам
    for admin_id in ADMIN_IDS:
        try:
            await bot.send_message(
                admin_id,
                f'<b><tg-emoji emoji-id="{EMOJI_CANCEL}">❌</tg-emoji> Новое обращение #{ticket_id}</b>\n\n'
                f'<b>Тип:</b> {problem_names.get(problem_type)}\n'
                f'<b>От:</b> {first_name} (@{username})\n'
                f'<b>ID:</b> <code>{user_id}</code>\n\n'
                f'<b>Сообщение:</b>\n{message.text}',
                parse_mode=ParseMode.HTML,
                reply_markup=InlineKeyboardMarkup(inline_keyboard=[
                    [InlineKeyboardButton(
                        text="Ответить",
                        callback_data=f"support_reply_{ticket_id}"
                    )],
                    [InlineKeyboardButton(
                        text="Закрыть обращение",
                        callback_data=f"support_close_{ticket_id}"
                    )]
                ])
            )
        except:
            pass
    
    await message.answer(
        f'<b><tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Обращение отправлено!</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Номер обращения: #{ticket_id}\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Наша поддержка ответит вам в ближайшее время.\n\n'
        f'<tg-emoji emoji-id="{EMOJI_SUPPORT}">👨‍💻</tg-emoji> Обычно мы отвечаем в течение 1-2 часов.',
        parse_mode=ParseMode.HTML
    )
    
    await state.clear()

@dp.callback_query(F.data.startswith("support_reply_"))
async def admin_reply_to_ticket(callback: CallbackQuery, state: FSMContext):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    ticket_id = callback.data.replace("support_reply_", "")
    
    await callback.message.answer(
        f'<b><tg-emoji emoji-id="{EMOJI_SUPPORT}">👨‍💻</tg-emoji> Ответ на обращение #{ticket_id}</b>\n\n'
        f'Напишите ваш ответ:',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Отмена", callback_data="admin_support_tickets")]
        ])
    )
    
    await state.update_data(ticket_id=ticket_id)
    await state.set_state(SupportStates.waiting_reply)
    await callback.answer()

@dp.message(SupportStates.waiting_reply)
async def send_admin_reply(message: Message, state: FSMContext):
    if message.from_user.id not in ADMIN_IDS:
        return
    
    data = await state.get_data()
    ticket_id = data.get("ticket_id")
    
    db = load_db()
    ticket = db["support_tickets"].get(ticket_id)
    
    if not ticket:
        await message.answer("❌ Обращение не найдено")
        await state.clear()
        return
    
    user_id = ticket["user_id"]
    
    # Отправляем ответ пользователю
    try:
        await bot.send_message(
            user_id,
            f'<b><tg-emoji emoji-id="{EMOJI_SUPPORT}">👨‍💻</tg-emoji> Ответ поддержки #{ticket_id}</b>\n\n'
            f'{message.text}',
            parse_mode=ParseMode.HTML
        )
        
        # Обновляем статус
        db["support_tickets"][ticket_id]["status"] = "answered"
        db["support_tickets"][ticket_id]["admin_reply"] = message.text
        db["support_tickets"][ticket_id]["answered_at"] = datetime.now().isoformat()
        save_db(db)
        
        await message.answer(
            f'<tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Ответ отправлен пользователю!',
            parse_mode=ParseMode.HTML
        )
    except:
        await message.answer("❌ Не удалось отправить ответ пользователю")
    
    await state.clear()

@dp.callback_query(F.data.startswith("support_close_"))
async def admin_close_ticket(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    ticket_id = callback.data.replace("support_close_", "")
    
    db = load_db()
    if ticket_id in db.get("support_tickets", {}):
        db["support_tickets"][ticket_id]["status"] = "closed"
        db["support_tickets"][ticket_id]["closed_at"] = datetime.now().isoformat()
        save_db(db)
        
        await callback.answer("✅ Обращение закрыто")
        await callback.message.edit_reply_markup(reply_markup=None)
    else:
        await callback.answer("❌ Обращение не найдено", show_alert=True)
    
@dp.message(TopUpStates.waiting_amount)
async def process_custom_amount(message: Message, state: FSMContext):
    try:
        amount = int(message.text)
        
        if amount < 50 or amount > 10000:
            await message.answer(
                f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Сумма должна быть от 50₽ до 10000₽',
                parse_mode=ParseMode.HTML
            )
            return
        
        stars_amount = int(amount * STARS_RATE)
        
        await message.answer(
            f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Пополнение баланса</b>\n\n'
            f'<tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> <b>Сумма:</b> {amount}₽\n\n'
            f'Выберите способ оплаты:',
            parse_mode=ParseMode.HTML,
            reply_markup=get_payment_keyboard(amount)
        )
        await state.clear()
        
    except ValueError:
        await message.answer(
            f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Пожалуйста, введите число',
            parse_mode=ParseMode.HTML
        )
@dp.callback_query(F.data == "back_to_main")
async def back_to_main(callback: CallbackQuery):
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> {VPN_NAME}</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Выберите действие:',
        parse_mode=ParseMode.HTML,
        reply_markup=get_main_menu_keyboard()
    )
    await callback.answer()
    
@dp.callback_query(F.data == "instruction_other")
async def instruction_other(callback: CallbackQuery):
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_PC}">🖥</tg-emoji> Инструкция для других платформ</b>\n\n'
        f'Здесь будет инструкция для Windows, macOS, Linux, TV.',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(
                text="◁ Назад",
                callback_data="instruction"
            )]
        ])
    )
    await callback.answer()

@dp.callback_query(F.data == "instruction_bypass")
async def instruction_bypass(callback: CallbackQuery):
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_FILE}">📖</tg-emoji> Инструкция по обходу белых списков</b>\n\n'
        f'Здесь будет инструкция по настройке и использованию обхода.',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(
                text="◁ Назад",
                callback_data="instruction"
            )]
        ])
    )
    await callback.answer()
    
@dp.callback_query(F.data == "instruction_ios")
async def instruction_ios(callback: CallbackQuery):
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Инструкция для iOS (iPhone/iPad)</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> <b>Выберите приложение:</b>\n\n'
        f'<b>1. Happ (рекомендуется)</b>\n'
        f'   <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Самый стабильный\n'
        f'   <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Простой и красивый интерфейс\n'
        f'   <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Автоматическая настройка\n\n'
        f'<b>2. Streisand</b>\n'
        f'   <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Хорошая альтернатива\n'
        f'   <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Поддержка всех протоколов\n'
        f'   <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Расширенные настройки\n\n'
        f'<b>3. V2RayTun</b>\n'
        f'   <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Для продвинутых пользователей\n'
        f'   <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Высокая скорость\n'
        f'   <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Много настроек\n\n'
        f'<tg-emoji emoji-id="{EMOJI_FILE}">📖</tg-emoji> <b>Как установить:</b>\n'
        f'1. <tg-emoji emoji-id="{EMOJI_DOWNLOAD}">⬇️</tg-emoji> Нажмите на кнопку с названием приложения выше\n'
        f'2. <tg-emoji emoji-id="{EMOJI_KEY}">🔗</tg-emoji> Откроется App Store\n'
        f'3. <tg-emoji emoji-id="{EMOJI_DOWNLOAD}">⬇️</tg-emoji> Нажмите "Получить" и установите\n'
        f'4. <tg-emoji emoji-id="{EMOJI_KEY}">🔑</tg-emoji> После установки вернитесь в бота\n\n'
        f'<tg-emoji emoji-id="{EMOJI_FILE}">📖</tg-emoji> <b>Как добавить ключ VPN:</b>\n'
        f'1. <tg-emoji emoji-id="{EMOJI_KEY}">🔑</tg-emoji> В главном меню бота нажмите "Мои ключи"\n'
        f'2. <tg-emoji emoji-id="{EMOJI_KEY}">🔑</tg-emoji> Выберите ваш ключ\n'
        f'3. <tg-emoji emoji-id="{EMOJI_KEY}">🔗</tg-emoji> Нажмите "Ссылка на подключение"\n'
        f'4. <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Откроется сайт с кнопками\n'
        f'5. <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> На сайте выберите кнопку с названием вашего приложения\n'
        f'6. <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Подписка автоматически добавится в приложение\n\n'
        f'<tg-emoji emoji-id="{EMOJI_FILE}">📖</tg-emoji> <b>Видео-инструкция по настройке:</b>',
        parse_mode=ParseMode.HTML,
        reply_markup=get_ios_apps_keyboard()
    )
    await callback.answer()

@dp.callback_query(F.data == "instruction_android")
async def instruction_android(callback: CallbackQuery):
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Инструкция для Android</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> <b>Выберите приложение:</b>\n\n'
        f'<b>1. Happ Proxy (рекомендуется)</b>\n'
        f'   <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Русский интерфейс\n'
        f'   <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Простая настройка\n'
        f'   <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Высокая стабильность\n\n'
        f'<b>2. V2RayTun</b>\n'
        f'   <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Самое популярное\n'
        f'   <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Много функций\n'
        f'   <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Регулярные обновления\n\n'
        f'<tg-emoji emoji-id="{EMOJI_FILE}">📖</tg-emoji> <b>Как установить:</b>\n'
        f'1. <tg-emoji emoji-id="{EMOJI_DOWNLOAD}">⬇️</tg-emoji> Нажмите на кнопку с названием приложения выше\n'
        f'2. <tg-emoji emoji-id="{EMOJI_KEY}">🔗</tg-emoji> Откроется Google Play\n'
        f'3. <tg-emoji emoji-id="{EMOJI_DOWNLOAD}">⬇️</tg-emoji> Нажмите "Установить"\n'
        f'4. <tg-emoji emoji-id="{EMOJI_KEY}">🔑</tg-emoji> После установки вернитесь в бота\n\n'
        f'<tg-emoji emoji-id="{EMOJI_FILE}">📖</tg-emoji> <b>Как добавить ключ VPN:</b>\n'
        f'1. <tg-emoji emoji-id="{EMOJI_KEY}">🔑</tg-emoji> В главном меню бота нажмите "Мои ключи"\n'
        f'2. <tg-emoji emoji-id="{EMOJI_KEY}">🔑</tg-emoji> Выберите ваш ключ\n'
        f'3. <tg-emoji emoji-id="{EMOJI_KEY}">🔗</tg-emoji> Нажмите "Ссылка на подключение"\n'
        f'4. <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Откроется сайт с кнопками\n'
        f'5. <tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> На сайте выберите кнопку с названием вашего приложения\n'
        f'6. <tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Подписка автоматически добавится в приложение\n\n'
        f'<tg-emoji emoji-id="{EMOJI_FILE}">📖</tg-emoji> <b>Видео-инструкция по настройке:</b>',
        parse_mode=ParseMode.HTML,
        reply_markup=get_android_apps_keyboard()
    )
    await callback.answer()

@dp.message(F.text == "/s")
async def admin_panel(message: Message):
    if message.from_user.id not in ADMIN_IDS:
        return

    # Создаем переменную, которой не хватало
    admin_text = (
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Админ-панель</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Выберите раздел управления:'
    )

    await message.answer(
        admin_text,
        parse_mode=ParseMode.HTML,
        reply_markup=get_admin_keyboard()
    )
    
@dp.callback_query(F.data == "admin_back")
async def admin_back(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    trial_enabled = db.get("settings", {}).get("trial_enabled", True)
    trial_status = "Включен ✅" if trial_enabled else "Выключен ❌"
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Админ-панель</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Панель управления ботом\n\n'
        f'<b>Статус тестового периода:</b> {trial_status}',
        parse_mode=ParseMode.HTML,
        reply_markup=get_admin_keyboard()
    )
    await callback.answer()

@dp.callback_query(F.data == "admin_trial_manage")
async def admin_trial_manage(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    trial_enabled = db.get("settings", {}).get("trial_enabled", True)
    status_text = "включен" if trial_enabled else "выключен"
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Управление тестовым периодом</b>\n\n'
        f'Текущий статус: <b>{status_text}</b>\n\n'
        f'Выберите действие:',
        parse_mode=ParseMode.HTML,
        reply_markup=get_trial_manage_keyboard()
    )
    await callback.answer()

@dp.callback_query(F.data == "admin_trial_enable")
async def admin_trial_enable(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    if "settings" not in db:
        db["settings"] = {}
    db["settings"]["trial_enabled"] = True
    save_db(db)
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Тестовый период включен</b>\n\n'
        f'Пользователи снова могут активировать тестовый период.',
        parse_mode=ParseMode.HTML,
        reply_markup=get_trial_manage_keyboard()
    )
    await callback.answer("✅ Тестовый период включен")

@dp.callback_query(F.data == "admin_trial_disable")
async def admin_trial_disable(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    if "settings" not in db:
        db["settings"] = {}
    db["settings"]["trial_enabled"] = False
    save_db(db)
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Тестовый период выключен</b>\n\n'
        f'Пользователи не смогут активировать тестовый период.',
        parse_mode=ParseMode.HTML,
        reply_markup=get_trial_manage_keyboard()
    )
    await callback.answer("❌ Тестовый период выключен")

@dp.callback_query(F.data == "admin_apps_manage")
async def admin_apps_manage(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Управление приложениями</b>\n\n'
        f'Выберите приложение для настройки видимости:',
        parse_mode=ParseMode.HTML,
        reply_markup=get_apps_manage_keyboard()
    )
    await callback.answer()

@dp.callback_query(F.data.startswith("admin_app_"))
async def admin_app_settings(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    app_name = callback.data.replace("admin_app_", "")
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">🛡️</tg-emoji> Настройки приложения {app_name.title()}</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_INFO}">ℹ️</tg-emoji> Функция в разработке.\n'
        f'Скоро здесь можно будет настраивать видимость приложения для отдельных пользователей.',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_apps_manage")]
        ])
    )
    await callback.answer()

@dp.callback_query(F.data == "admin_stats")
async def admin_statistics(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    total_users = len(db.get("users", {}))
    subscribed_users = sum(1 for u in db.get("users", {}).values() if u.get("subscribed"))
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_STATS}">📈</tg-emoji> Статистика бота</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_PEOPLE}">👥</tg-emoji> <b>Всего пользователей:</b> {total_users}\n'
        f'<tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> <b>Подписаны на канал:</b> {subscribed_users}',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_back")]
        ])
    )
    await callback.answer()
    
@dp.callback_query(F.data == "admin_users_manage")
async def admin_users_manage(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_PEOPLE}">👥</tg-emoji> Управление пользователями</b>\n\n'
        f'Выберите действие:',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="📋 Список всех пользователей", callback_data="admin_list_all_users")],
            [InlineKeyboardButton(text="✅ Активные пользователи", callback_data="admin_list_active_users")],
            [InlineKeyboardButton(text="💰 Пользователи с балансом", callback_data="admin_list_users_balance")],
            [InlineKeyboardButton(text="🔑 Пользователи с подпиской", callback_data="admin_list_subscribed")],
            [InlineKeyboardButton(text="🔍 Поиск пользователя", callback_data="admin_search_user")],
            [InlineKeyboardButton(text="🚫 Заблокированные", callback_data="admin_list_blocked")],
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_back")]
        ])
    )
    await callback.answer()

@dp.callback_query(F.data == "admin_list_all_users")
async def admin_list_all_users(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    users = db.get("users", {})
    
    total = len(users)
    users_list = ""
    
    for idx, (user_id, user_data) in enumerate(list(users.items())[:10], 1):
        name = user_data.get("first_name", "Нет имени")
        username = user_data.get("username", "Нет")
        balance = user_data.get("balance", 0)
        users_list += f'{idx}. {name} (@{username})\n   ID: <code>{user_id}</code> | Баланс: {balance}₽\n\n'
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_PEOPLE}">👥</tg-emoji> Список пользователей</b>\n\n'
        f'Всего: {total}\n'
        f'Показано первых 10:\n\n{users_list}',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_users_manage")]
        ])
    )
    await callback.answer()

@dp.callback_query(F.data == "admin_list_active_users")
async def admin_list_active_users(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    users = db.get("users", {})
    
    # Считаем активными тех, кто был активен в последние 7 дней
    active_users = []
    for user_id, user_data in users.items():
        if user_data.get("subscribed"):
            active_users.append((user_id, user_data))
    
    total = len(active_users)
    users_list = ""
    
    for idx, (user_id, user_data) in enumerate(active_users[:10], 1):
        name = user_data.get("first_name", "Нет имени")
        users_list += f'{idx}. {name} (ID: <code>{user_id}</code>)\n'
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Активные пользователи</b>\n\n'
        f'Всего активных: {total}\n'
        f'Показано первых 10:\n\n{users_list}',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_users_manage")]
        ])
    )
    await callback.answer()

@dp.callback_query(F.data == "admin_finances")
async def admin_finances(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    users = db.get("users", {})
    
    total_balance = sum(user.get("balance", 0) for user in users.values())
    users_with_balance = sum(1 for user in users.values() if user.get("balance", 0) > 0)
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> Финансы</b>\n\n'
        f'<b>Общая статистика:</b>\n'
        f'• Пользователей с балансом: {users_with_balance}\n'
        f'• Общий баланс всех пользователей: {total_balance}₽\n\n'
        f'Выберите действие:',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="💸 Выдать баланс", callback_data="admin_give_balance")],
            [InlineKeyboardButton(text="💸 Забрать баланс", callback_data="admin_take_balance")],
            [InlineKeyboardButton(text="📊 История транзакций", callback_data="admin_transactions")],
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_back")]
        ])
    )
    await callback.answer()

@dp.callback_query(F.data == "admin_subscriptions")
async def admin_subscriptions(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    users = db.get("users", {})
    
    subscribed = sum(1 for user in users.values() if user.get("subscribed"))
    active_keys = sum(user.get("active_keys", 0) for user in users.values())
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_KEY}">🔑</tg-emoji> Управление подписками</b>\n\n'
        f'<b>Статистика:</b>\n'
        f'• Подписано на канал: {subscribed}\n'
        f'• Активных ключей: {active_keys}\n\n'
        f'Выберите действие:',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="➕ Выдать подписку", callback_data="admin_give_subscription")],
            [InlineKeyboardButton(text="➖ Забрать подписку", callback_data="admin_revoke_subscription")],
            [InlineKeyboardButton(text="📋 Список подписок", callback_data="admin_list_subscribed")],
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_back")]
        ])
    )
    await callback.answer()

@dp.callback_query(F.data == "admin_settings")
async def admin_settings_menu(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">⚙️</tg-emoji> Настройки бота</b>\n\n'
        f'Выберите раздел:',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🎁 Управление тестовым периодом", callback_data="admin_trial_manage")],
            [InlineKeyboardButton(text="📱 Управление приложениями", callback_data="admin_apps_manage")],
            [InlineKeyboardButton(text="📢 Рассылка", callback_data="admin_broadcast")],
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_back")]
        ])
    )
    await callback.answer()

@dp.callback_query(F.data == "admin_support_tickets")
async def admin_support_tickets(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    tickets = db.get("support_tickets", {})
    
    open_tickets = sum(1 for t in tickets.values() if t.get("status") == "open")
    answered_tickets = sum(1 for t in tickets.values() if t.get("status") == "answered")
    closed_tickets = sum(1 for t in tickets.values() if t.get("status") == "closed")
    
    tickets_list = ""
    for ticket_id, ticket in list(tickets.items())[:5]:
        if ticket.get("status") == "open":
            status_emoji = "🔴"
        elif ticket.get("status") == "answered":
            status_emoji = "🟡"
        else:
            status_emoji = "🟢"
        
        tickets_list += f'{status_emoji} #{ticket_id} - {ticket.get("first_name")} ({ticket.get("problem_type")})\n'
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_SUPPORT}">📨</tg-emoji> Обращения поддержки</b>\n\n'
        f'<b>Статистика:</b>\n'
        f'🔴 Открытых: {open_tickets}\n'
        f'🟡 Отвеченных: {answered_tickets}\n'
        f'🟢 Закрытых: {closed_tickets}\n\n'
        f'<b>Последние обращения:</b>\n{tickets_list if tickets_list else "Нет обращений"}',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_back")]
        ])
    )
    await callback.answer()

# === ВЫДАЧА БАЛАНСА ===
class AdminBalanceStates(StatesGroup):
    waiting_user_id = State()
    waiting_amount = State()
    
class AdminTakeBalanceStates(StatesGroup):
    waiting_user_id = State()
    waiting_amount = State()

class AdminBlockStates(StatesGroup):
    waiting_user_id = State()
    
class AdminBroadcastStates(StatesGroup):
    waiting_message = State()

@dp.callback_query(F.data == "admin_give_balance")
async def admin_give_balance_start(callback: CallbackQuery, state: FSMContext):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_MONEY}">💸</tg-emoji> Выдача баланса</b>\n\n'
        f'Введите ID пользователя:',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Отмена", callback_data="admin_finances")]
        ])
    )
    await state.set_state(AdminBalanceStates.waiting_user_id)
    await callback.answer()

@dp.message(AdminBalanceStates.waiting_user_id)
async def admin_give_balance_get_id(message: Message, state: FSMContext):
    if message.from_user.id not in ADMIN_IDS:
        return
    
    try:
        user_id = message.text.strip()
        db = load_db()
        
        if user_id not in db.get("users", {}):
            await message.answer(
                f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Пользователь с ID {user_id} не найден',
                parse_mode=ParseMode.HTML
            )
            return
        
        user_data = db["users"][user_id]
        name = user_data.get("first_name", "Нет имени")
        
        await state.update_data(user_id=user_id)
        await state.set_state(AdminBalanceStates.waiting_amount)
        
        await message.answer(
            f'<b><tg-emoji emoji-id="{EMOJI_MONEY}">💸</tg-emoji> Выдача баланса</b>\n\n'
            f'Пользователь: {name} (ID: <code>{user_id}</code>)\n'
            f'Текущий баланс: {user_data.get("balance", 0)}₽\n\n'
            f'Введите сумму для начисления:',
            parse_mode=ParseMode.HTML
        )
        
    except Exception as e:
        await message.answer(f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Ошибка: {e}', parse_mode=ParseMode.HTML)

@dp.message(AdminBalanceStates.waiting_amount)
async def admin_give_balance_process(message: Message, state: FSMContext):
    if message.from_user.id not in ADMIN_IDS:
        return
    
    try:
        amount = int(message.text)
        
        if amount <= 0:
            await message.answer(
                f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Сумма должна быть больше 0',
                parse_mode=ParseMode.HTML
            )
            return
        
        data = await state.get_data()
        user_id = data.get("user_id")
        
        db = load_db()
        old_balance = db["users"][user_id].get("balance", 0)
        db["users"][user_id]["balance"] = old_balance + amount
        
        # Сохраняем транзакцию
        if "transactions" not in db:
            db["transactions"] = []
        
        db["transactions"].append({
            "type": "admin_give",
            "user_id": user_id,
            "amount": amount,
            "admin_id": message.from_user.id,
            "timestamp": datetime.now().isoformat()
        })
        
        save_db(db)
        
        # Уведомляем пользователя
        try:
            await bot.send_message(
                user_id,
                f'<b><tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> Пополнение баланса</b>\n\n'
                f'Администратор начислил вам {amount}₽\n'
                f'Новый баланс: {old_balance + amount}₽',
                parse_mode=ParseMode.HTML
            )
        except:
            pass
        
        await message.answer(
            f'<b><tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Баланс успешно начислен!</b>\n\n'
            f'Пользователь: <code>{user_id}</code>\n'
            f'Начислено: {amount}₽\n'
            f'Было: {old_balance}₽\n'
            f'Стало: {old_balance + amount}₽',
            parse_mode=ParseMode.HTML
        )
        
        await state.clear()
        
    except ValueError:
        await message.answer(
            f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Введите число',
            parse_mode=ParseMode.HTML
        )

# === ЗАБРАТЬ БАЛАНС ===
@dp.callback_query(F.data == "admin_take_balance")
async def admin_take_balance_start(callback: CallbackQuery, state: FSMContext):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Списание баланса</b>\n\n'
        f'Введите ID пользователя:',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Отмена", callback_data="admin_finances")]
        ])
    )
    await state.set_state(AdminTakeBalanceStates.waiting_user_id)
    await callback.answer()

@dp.message(AdminTakeBalanceStates.waiting_user_id)
async def admin_take_balance_get_id(message: Message, state: FSMContext):
    if message.from_user.id not in ADMIN_IDS:
        return
    
    try:
        user_id = message.text.strip()
        db = load_db()
        
        if user_id not in db.get("users", {}):
            await message.answer(
                f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Пользователь с ID {user_id} не найден',
                parse_mode=ParseMode.HTML
            )
            return
        
        user_data = db["users"][user_id]
        name = user_data.get("first_name", "Нет имени")
        
        await state.update_data(user_id=user_id)
        await state.set_state(AdminTakeBalanceStates.waiting_amount)
        
        await message.answer(
            f'<b><tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Списание баланса</b>\n\n'
            f'Пользователь: {name} (ID: <code>{user_id}</code>)\n'
            f'Текущий баланс: {user_data.get("balance", 0)}₽\n\n'
            f'Введите сумму для списания:',
            parse_mode=ParseMode.HTML
        )
        
    except Exception as e:
        await message.answer(f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Ошибка: {e}', parse_mode=ParseMode.HTML)

@dp.message(AdminTakeBalanceStates.waiting_amount)
async def admin_take_balance_process(message: Message, state: FSMContext):
    if message.from_user.id not in ADMIN_IDS:
        return
    
    try:
        amount = int(message.text)
        
        if amount <= 0:
            await message.answer(
                f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Сумма должна быть больше 0',
                parse_mode=ParseMode.HTML
            )
            return
        
        data = await state.get_data()
        user_id = data.get("user_id")
        
        db = load_db()
        old_balance = db["users"][user_id].get("balance", 0)
        
        if old_balance < amount:
            await message.answer(
                f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Недостаточно средств!\n'
                f'На балансе: {old_balance}₽\n'
                f'Попытка списать: {amount}₽',
                parse_mode=ParseMode.HTML
            )
            return
        
        db["users"][user_id]["balance"] = old_balance - amount
        
        # Сохраняем транзакцию
        if "transactions" not in db:
            db["transactions"] = []
        
        db["transactions"].append({
            "type": "admin_take",
            "user_id": user_id,
            "amount": amount,
            "admin_id": message.from_user.id,
            "timestamp": datetime.now().isoformat()
        })
        
        save_db(db)
        
        # Уведомляем пользователя
        try:
            await bot.send_message(
                user_id,
                f'<b><tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Списание баланса</b>\n\n'
                f'Администратор списал с вашего баланса {amount}₽\n'
                f'Новый баланс: {old_balance - amount}₽',
                parse_mode=ParseMode.HTML
            )
        except:
            pass
        
        await message.answer(
            f'<b><tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Баланс успешно списан!</b>\n\n'
            f'Пользователь: <code>{user_id}</code>\n'
            f'Списано: {amount}₽\n'
            f'Было: {old_balance}₽\n'
            f'Стало: {old_balance - amount}₽',
            parse_mode=ParseMode.HTML
        )
        
        await state.clear()
        
    except ValueError:
        await message.answer(
            f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Введите число',
            parse_mode=ParseMode.HTML
        )

# === СПИСОК ПОЛЬЗОВАТЕЛЕЙ С БАЛАНСОМ ===
@dp.callback_query(F.data == "admin_list_users_balance")
async def admin_list_users_with_balance(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    users = db.get("users", {})
    
    users_with_balance = [(uid, udata) for uid, udata in users.items() if udata.get("balance", 0) > 0]
    users_with_balance.sort(key=lambda x: x[1].get("balance", 0), reverse=True)
    
    users_list = ""
    for idx, (user_id, user_data) in enumerate(users_with_balance[:10], 1):
        name = user_data.get("first_name", "Нет имени")
        balance = user_data.get("balance", 0)
        users_list += f'{idx}. {name} - {balance}₽\n   ID: <code>{user_id}</code>\n\n'
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_MONEY}">💰</tg-emoji> Пользователи с балансом</b>\n\n'
        f'Всего: {len(users_with_balance)}\n'
        f'Показано ТОП-10:\n\n{users_list if users_list else "Нет пользователей с балансом"}',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_users_manage")]
        ])
    )
    await callback.answer()

# === ИСТОРИЯ ТРАНЗАКЦИЙ ===
@dp.callback_query(F.data == "admin_transactions")
async def admin_show_transactions(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    transactions = db.get("transactions", [])
    
    trans_list = ""
    for idx, trans in enumerate(reversed(transactions[-10:]), 1):
        trans_type = "➕ Начисление" if trans["type"] == "admin_give" else "➖ Списание"
        amount = trans["amount"]
        user_id = trans["user_id"]
        timestamp = trans["timestamp"].split("T")[0]
        
        trans_list += f'{idx}. {trans_type} {amount}₽\n   User: <code>{user_id}</code> | {timestamp}\n\n'
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_STATS}">📊</tg-emoji> История транзакций</b>\n\n'
        f'Всего: {len(transactions)}\n'
        f'Последние 10:\n\n{trans_list if trans_list else "Нет транзакций"}',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_finances")]
        ])
    )
    await callback.answer()

# === ЗАБЛОКИРОВАННЫЕ ПОЛЬЗОВАТЕЛИ ===
@dp.callback_query(F.data == "admin_list_blocked")
async def admin_list_blocked_users(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    db = load_db()
    users = db.get("users", {})
    
    blocked = [(uid, udata) for uid, udata in users.items() if udata.get("blocked", False)]
    
    users_list = ""
    for idx, (user_id, user_data) in enumerate(blocked[:10], 1):
        name = user_data.get("first_name", "Нет имени")
        users_list += f'{idx}. {name}\n   ID: <code>{user_id}</code>\n\n'
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_CROSS}">🚫</tg-emoji> Заблокированные пользователи</b>\n\n'
        f'Всего: {len(blocked)}\n'
        f'Показано: {min(len(blocked), 10)}\n\n{users_list if users_list else "Нет заблокированных"}',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🚫 Заблокировать пользователя", callback_data="admin_block_user")],
            [InlineKeyboardButton(text="✅ Разблокировать пользователя", callback_data="admin_unblock_user")],
            [InlineKeyboardButton(text="◁ Назад", callback_data="admin_users_manage")]
        ])
    )
    await callback.answer()

# === РАССЫЛКА ===
@dp.callback_query(F.data == "admin_broadcast")
async def admin_broadcast_start(callback: CallbackQuery, state: FSMContext):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    await callback.message.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_LOCK}">📢</tg-emoji> Рассылка</b>\n\n'
        f'Отправьте сообщение для рассылки всем пользователям:',
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="◁ Отмена", callback_data="admin_settings", style="danger")]
        ])
    )
    await state.set_state(AdminBroadcastStates.waiting_message)
    await callback.answer()

@dp.message(AdminBroadcastStates.waiting_message)
async def admin_broadcast_send(message: Message, state: FSMContext):
    if message.from_user.id not in ADMIN_IDS:
        return
    
    db = load_db()
    users = db.get("users", {})
    
    success = 0
    failed = 0
    
    status_msg = await message.answer(
        f'<tg-emoji emoji-id="{EMOJI_LOCK}">📢</tg-emoji> Начинаю рассылку...',
        parse_mode=ParseMode.HTML
    )
    
    for user_id in users.keys():
        try:
            await bot.copy_message(
                chat_id=int(user_id),
                from_chat_id=message.chat.id,
                message_id=message.message_id
            )
            success += 1
        except:
            failed += 1
        
        await asyncio.sleep(0.05)
    
    await status_msg.edit_text(
        f'<b><tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Рассылка завершена!</b>\n\n'
        f'<tg-emoji emoji-id="{EMOJI_CHECK}">✅</tg-emoji> Успешно: {success}\n'
        f'<tg-emoji emoji-id="{EMOJI_CROSS}">❌</tg-emoji> Ошибок: {failed}',
        parse_mode=ParseMode.HTML
    )
    
    await state.clear()

# === ЗАГЛУШКИ для остальных функций ===
@dp.callback_query(F.data == "admin_search_user")
@dp.callback_query(F.data == "admin_block_user")
@dp.callback_query(F.data == "admin_unblock_user")
@dp.callback_query(F.data == "admin_give_subscription")
@dp.callback_query(F.data == "admin_revoke_subscription")
@dp.callback_query(F.data == "admin_list_subscribed")
async def admin_feature_placeholder(callback: CallbackQuery):
    if callback.from_user.id not in ADMIN_IDS:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    await callback.answer("⏳ Функция в разработке", show_alert=True)

async def main():
    init_db()
    print("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main()) 