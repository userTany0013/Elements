... = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text=''),
     KeyboardButton(text='')],
],
resize_keyboard=True,
input_field_placeholder=''
)

async def ...():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text=''),
         KeyboardButton(text='')],
    ],
resize_keyboard=True,
input_field_placeholder=''
)



... = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='', callback_data='')],
    [InlineKeyboardButton(text='', callback_data='')]
])

async def ...():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text='', callback_data='')],
        [InlineKeyboardButton(text=f'', callback_data='')]
    ])



async def ...():
    keyboard = InlineKeyboardBuilder()
    keyboard.add(InlineKeyboardButton(text='', callback_data=''))
    return keyboard.adjust(2).as_markup()