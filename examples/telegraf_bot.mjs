// Premium emoji with Telegraf.   npm install telegraf
// Set BOT_TOKEN to the token from @BotFather. The bot's owner needs Telegram Premium.
import { Telegraf } from "telegraf";

const text = '<tg-emoji emoji-id="5206607081334906820">✔️</tg-emoji> Your bot can use premium emoji';
const keyboard = { inline_keyboard: [[
  { text: "Settings", callback_data: "settings", icon_custom_emoji_id: "5341715473882955310" },
  { text: "Help", callback_data: "help", icon_custom_emoji_id: "5314504236132747481" },
]] };

const bot = new Telegraf(process.env.BOT_TOKEN);
bot.start(ctx => ctx.reply(text, { parse_mode: "HTML", reply_markup: keyboard }));
bot.launch();
