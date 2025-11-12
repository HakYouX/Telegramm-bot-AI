# Telegram AI Bot with G4F

 Telegram bot with artificial intelligence, using free AI providers through the G4F library.

## How the Program Works

### 📁 Project Structure
```
telegram-ai-bot/
├── bot.py              # Main bot code
├── requirements.txt    # Project dependencies
├── README.md          # Documentation
└── .gitignore         # Excluded files
```

### 🔧 Main Components

#### 1. **Bot Initialization** (`bot.py:36-41`)
```python
app = Application.builder().token(TELEGRAM_API_KEY).build()
```
- Creates a Telegram bot instance with your API key
- Configures command and message handlers

#### 2. **Dialogue History Storage** (`bot.py:17`)
```python
user_dialogs = {}
```
- Dictionary stores message history for each user
- Key: `user_id`, Value: list of messages in format `[{"role": "user/assistant", "content": "text"}]`

#### 3. **/start Command** (`bot.py:20-24`)
```python
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    user_dialogs[user_id] = []  # Clear history
    await update.message.reply_text("Hello! I'm your AI assistant...")
```
- Triggered by `/start` command
- Creates new dialogue history for user
- Sends welcome message

#### 4. **Message Processing** (`bot.py:27-54`)
```python
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
```
**Processing Steps:**
1. **Gets user ID and message text**
2. **Sends "Processing your request..."** - work indicator
3. **Adds message to dialogue history**
4. **Sends request to AI via G4F**
5. **Receives response and adds to history**
6. **Replaces indicator with final response**

#### 5. **G4F AI Integration** (`bot.py:44-48`)
```python
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=user_dialogs[user_id],  # Entire dialogue history
    web_search=False
)
```
- Uses `gpt-4o-mini` model
- Passes entire dialogue history to maintain context
- Disables web search for speed

### 🔄 Workflow

```
User → Telegram → Bot → G4F AI → Bot → User
    ↓         ↓        ↓       ↓       ↓       ↓
   Message  Receives  Processes Generates  Sends   Receives
            message   request  response   response response
```

### 💾 Data Storage

**In memory (RAM):**
```python
user_dialogs = {
    5778128940: [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hello! How are you?"},
        {"role": "user", "content": "What is AI?"},
        # ...
    ],
    # other users...
}
```

### ⚡ Implementation Features

1. **Asynchronous** - uses `async/await` for handling multiple requests
2. **Dialogue Context** - remembers entire conversation history with user
3. **Work Indicator** - shows "Processing..." during generation
4. **Error Handling** - catches exceptions and notifies user
5. **User Isolation** - each user has their own history

### 🛠 Tech Stack

- **Python 3.7+** - main programming language
- **python-telegram-bot** - Telegram API integration
- **G4F** - access to free AI models
- **nest-asyncio** - nested async loop handling

### 🎯 Bot Commands

- `/start` - start new dialogue (clears history)
- `Any text` - get response from AI

### 🔒 Security

- **In-memory history** - data not saved to disk
- **User isolation** - users cannot see others' dialogues
- **API key in code** - needs replacement with secure storage

### 📈 Performance

- **Fast responses** - work indicator prevents users thinking bot "froze"
- **Efficient memory** - history stored only during bot operation
- **Scalability** - async architecture handles multiple requests
