import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Item, ScrapeResult } from '../models/item.model';

@Injectable({
  providedIn: 'root'
})
export class ItemService {
  private apiUrl = 'http://localhost:8000'; // FastAPI URL

  constructor(private http: HttpClient) { }

  getItems(): Observable<Item[]> {
    // Mock implementation until backend is fully ready
    return this.http.get<Item[]>(`${this.apiUrl}/items`);
  }

  previewUrl(url: string): Observable<ScrapeResult> {
    return this.http.post<ScrapeResult>(`${this.apiUrl}/items/preview`, { url });
  }

  createItem(item: Item): Observable<Item> {
    return this.http.post<Item>(`${this.apiUrl}/items/`, item);
  }
}
