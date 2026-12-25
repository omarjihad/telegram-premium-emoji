export interface Emoji {
  id: string; look: string; ar: string; tags: string; emoji: string; colors: string[]; animated: boolean;
  category: string; pack: string; n: number; safe: boolean; same_as: string; sheet: string; number: number;
}
export interface SearchOptions { color?: string; animated?: boolean; category?: string; pack?: string; limit?: number; unsafe?: boolean }
export function search(query: string, options?: SearchOptions): Emoji[];
export function get(id: string): Emoji | undefined;
export function pickSet(buttons: string[], pack?: string): { pack: string; items: { button: string; emoji: Emoji | null; same_pack: boolean }[] };
export function tag(emoji: Emoji): string;
export function button<T extends object>(emoji: Emoji, text: string, rest?: T): { text: string; icon_custom_emoji_id: string } & T;
