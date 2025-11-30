export interface Item {
    id?: string;
    url: string;
    title: string;
    description?: string;
    image_url?: string;
    category?: string;
    tags?: string[];
    status: 'inbox' | 'reading' | 'completed' | 'archived';
    created_at?: Date;
}

export interface ScrapeResult {
    title: string;
    description: string;
    image_url: string;
    site_name: string;
    original_url: string;
}
