@router.message(CommandStart())
@router.message(Command())
@router.message(F.text == '', F.photo, F.contact)
@router.message(StateFilter(''))

@router.callback_query(F.data  == '')
@router.callback_query(F.data.startswith(''))
@router.callback_query(StateFilter(''))




async def ...(message: Message, state: FSMContext):
async def ...(callback: CallbackQuery, state: FSMContext):
async def ...(event: Message | CallbackQuery, state: FSMContext):



if isinstance(event, Message):
else:



await message.answer('', reply_markup=await kb. ...)
await callback.message.answer('', reply_markup=await kb. ...)

await event.answer('', reply_markup=await kb. ...)
await event.message.answer('', reply_markup=await kb. ...)

await message.answer_photo(photo=image, caption='', reply_markup=await kb. ...))
await callback.message.answer_photo(photo=image, caption='', reply_markup=await kb. ...))

await message.bot.send_message(tg_id, text='')
await callback.message.bot.send_message(tg_id, text='')



await state.set_state('')
await state.update_data(...=...)
await state.clear()

data = await state.get_data()
... = data.get('')


... = await ...(message.text.split('_')[1])
... = await ...(callback.data.split('_')[1])

image_id = massage.photo[-1].file_id
