import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ItemService } from '../../core/services/item.service';
import { Item } from '../../core/models/item.model';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="space-y-6">
      <!-- Input Section -->
      <div class="bg-white p-6 rounded-lg shadow-sm border border-gray-200">
        <h2 class="text-lg font-semibold mb-4">Guardar nuevo enlace</h2>
        <div class="flex gap-4">
          <input 
            type="text" 
            [(ngModel)]="newUrl" 
            placeholder="Pega una URL aquí (Youtube, Artículo, etc.)"
            class="flex-1 p-2 border border-gray-300 rounded-md focus:ring-indigo-500 focus:border-indigo-500"
          >
          <button 
            (click)="previewLink()"
            class="bg-indigo-600 text-white px-4 py-2 rounded-md hover:bg-indigo-700 transition-colors"
            [disabled]="loading"
          >
            {{ loading ? 'Analizando...' : 'Guardar' }}
          </button>
        </div>
      </div>

      <!-- Items Grid -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div *ngFor="let item of items" class="bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden hover:shadow-md transition-shadow">
          <div class="h-48 bg-gray-200 relative">
            <img *ngIf="item.image_url" [src]="item.image_url" class="w-full h-full object-cover">
            <div *ngIf="!item.image_url" class="w-full h-full flex items-center justify-center text-gray-400">
              <span class="text-4xl">📄</span>
            </div>
            <span class="absolute top-2 right-2 bg-white/90 px-2 py-1 rounded text-xs font-medium text-gray-700">
              {{ item.category || 'General' }}
            </span>
          </div>
          <div class="p-4">
            <h3 class="font-semibold text-gray-900 mb-2 line-clamp-2">{{ item.title }}</h3>
            <p class="text-sm text-gray-500 mb-4 line-clamp-3">{{ item.description }}</p>
            <div class="flex justify-between items-center">
              <span class="text-xs text-gray-400">{{ item.created_at | date }}</span>
              <button class="text-indigo-600 text-sm font-medium hover:text-indigo-800">
                Leer ahora
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  `
})
export class DashboardComponent implements OnInit {
  items: Item[] = [];
  newUrl: string = '';
  loading: boolean = false;

  constructor(private itemService: ItemService) {}

  ngOnInit() {
    // Mock data for now
    this.items = [
      {
        url: 'https://angular.io',
        title: 'Aprende Angular desde cero',
        description: 'Tutorial completo para dominar el framework de Google.',
        status: 'inbox',
        category: 'Tecnología',
        created_at: new Date()
      }
    ];
  }

  previewLink() {
    if (!this.newUrl) return;
    
    this.loading = true;
    this.itemService.previewUrl(this.newUrl).subscribe({
      next: (result) => {
        // Crear el objeto item con los datos del scraping
        const newItem: Item = {
          url: result.original_url,
          title: result.title,
          description: result.description,
          image_url: result.image_url,
          status: 'inbox'
        };

        // Guardar en el backend
        this.itemService.createItem(newItem).subscribe({
          next: (createdItem) => {
            this.items.unshift(createdItem); // Añadir al principio de la lista
            this.newUrl = '';
            this.loading = false;
          },
          error: (err) => {
            console.error('Error creating item:', err);
            this.loading = false;
          }
        });
      },
      error: (err) => {
        console.error('Error previewing url:', err);
        this.loading = false;
      }
    });
  }
}
