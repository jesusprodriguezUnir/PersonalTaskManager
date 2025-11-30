-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Enable pgvector for future semantic search (optional but recommended)
CREATE EXTENSION IF NOT EXISTS vector;

-- 1. USERS (Managed by Supabase Auth, but we can add a profile table if needed)
-- For this MVP, we'll reference auth.users directly in other tables.

-- 2. CATEGORIES
CREATE TABLE public.categories (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE, -- NULL means system category
    name TEXT NOT NULL,
    slug TEXT NOT NULL,
    color TEXT DEFAULT '#6366f1',
    icon TEXT DEFAULT 'folder',
    keywords TEXT[] DEFAULT '{}', -- Keywords for auto-classification
    created_at TIMESTAMPTZ DEFAULT NOW(),
    
    UNIQUE(user_id, slug)
);

-- Insert System Categories
INSERT INTO public.categories (name, slug, color, icon, keywords) VALUES
('Tecnología', 'tech', '#3b82f6', 'code', ARRAY['python', 'javascript', 'code', 'programming', 'software', 'api', 'linux', 'angular', 'react']),
('Cocina', 'cooking', '#f97316', 'chef-hat', ARRAY['receta', 'cocina', 'ingredientes', 'horno', 'salsa', 'comida', 'chef']),
('Ciencia', 'science', '#10b981', 'flask', ARRAY['ciencia', 'investigación', 'estudio', 'paper', 'nasa', 'biología', 'física']),
('Negocios', 'business', '#64748b', 'briefcase', ARRAY['startup', 'negocio', 'dinero', 'finanzas', 'marketing', 'ventas']),
('Salud', 'health', '#ef4444', 'heart', ARRAY['salud', 'ejercicio', 'dieta', 'medicina', 'bienestar', 'fitness']),
('Entretenimiento', 'entertainment', '#8b5cf6', 'film', ARRAY['película', 'serie', 'cine', 'música', 'juego', 'videojuego']),
('Otros', 'others', '#94a3b8', 'bookmark', ARRAY[]::text[]);

-- 3. ITEMS (The core content)
CREATE TABLE public.items (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    
    -- Content Data
    url TEXT NOT NULL,
    title TEXT,
    description TEXT,
    image_url TEXT,
    source_type TEXT CHECK (source_type IN ('youtube', 'article', 'podcast', 'paper', 'other')),
    
    -- Classification
    category_id UUID REFERENCES public.categories(id) ON DELETE SET NULL,
    auto_tags TEXT[] DEFAULT '{}',
    
    -- Status & Priority
    status TEXT NOT NULL DEFAULT 'inbox' CHECK (status IN ('inbox', 'reading', 'completed', 'archived')),
    is_favorite BOOLEAN DEFAULT false,
    priority INTEGER DEFAULT 0 CHECK (priority BETWEEN 0 AND 3), -- 0: None, 1: Low, 2: Medium, 3: High
    
    -- Scheduling / Integrations
    scheduled_at TIMESTAMPTZ,
    calendar_event_id TEXT,
    calendar_provider TEXT CHECK (calendar_provider IN ('google', 'outlook')),
    
    -- Metadata
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    completed_at TIMESTAMPTZ
);

-- 4. USER INTEGRATIONS (Tokens)
CREATE TABLE public.user_integrations (
    user_id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    
    -- Spotify
    spotify_access_token TEXT,
    spotify_refresh_token TEXT,
    spotify_expires_at TIMESTAMPTZ,
    
    -- Google Calendar
    google_access_token TEXT,
    google_refresh_token TEXT,
    google_expires_at TIMESTAMPTZ,
    
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 5. INDEXES
CREATE INDEX idx_items_user_status ON public.items(user_id, status);
CREATE INDEX idx_items_category ON public.items(category_id);
CREATE INDEX idx_items_scheduled ON public.items(scheduled_at) WHERE scheduled_at IS NOT NULL;

-- 6. RLS POLICIES (Row Level Security)
ALTER TABLE public.items ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.categories ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.user_integrations ENABLE ROW LEVEL SECURITY;

-- Items Policies
CREATE POLICY "Users can view their own items" ON public.items
    FOR SELECT USING (auth.uid() = user_id);

CREATE POLICY "Users can insert their own items" ON public.items
    FOR INSERT WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update their own items" ON public.items
    FOR UPDATE USING (auth.uid() = user_id);

CREATE POLICY "Users can delete their own items" ON public.items
    FOR DELETE USING (auth.uid() = user_id);

-- Categories Policies
CREATE POLICY "Users can view system categories and their own" ON public.categories
    FOR SELECT USING (user_id IS NULL OR auth.uid() = user_id);

CREATE POLICY "Users can manage their own categories" ON public.categories
    FOR ALL USING (auth.uid() = user_id);

-- Integrations Policies
CREATE POLICY "Users can manage their own integrations" ON public.user_integrations
    FOR ALL USING (auth.uid() = user_id);

-- 7. TRIGGERS
-- Auto-update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_items_updated_at
    BEFORE UPDATE ON public.items
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_integrations_updated_at
    BEFORE UPDATE ON public.user_integrations
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
