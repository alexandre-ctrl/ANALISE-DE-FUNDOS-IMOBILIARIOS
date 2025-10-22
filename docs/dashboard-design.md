# Design e UX Sugerido para o Dashboard

## Visão Geral do Dashboard
O dashboard do FiiSense será um painel responsivo e intuitivo, focado em análise de FIIs com visualizações claras e ações rápidas. O design seguirá princípios de UX moderna com foco em usabilidade e performance.

## Layout Principal

### Header
```
┌─────────────────────────────────────────────────────────────┐
│ FiiSense                [Perfil] [Notificações] [Menu]       │
├─────────────────────────────────────────────────────────────┤
│ Plano: Pro (15/20 FIIs)  │  Última atualização: 10:30:15    │
└─────────────────────────────────────────────────────────────┘
```

### Barra Lateral de Navegação
```
📊 Dashboard
🏠 Meus FIIs
🔍 Explorar FIIs
📈 Análises
🔔 Alertas
👤 Perfil
⚙️  Configurações
```

## Seções do Dashboard

### 1. Visão Geral (Cards Principais)
```
┌─────────────────┬─────────────────┬─────────────────┬─────────────────┐
│ 💰 Total Invest │ 📈 Performance  │ 💎 Dividendos   │ 🎯 Oportunidades│
│ R$ 150.000,00   │ +12.5% (mês)    │ R$ 2.850,00     │ 3 recomendações │
│ +5.2% (ano)     │ +8.3% (ano)     │ +15.8% (ano)    │                 │
└─────────────────┴─────────────────┴─────────────────┴─────────────────┘
```

### 2. Gráfico de Rentabilidade (Principal)
```
┌─────────────────────────────────────────────────────────────┐
│ 📊 Rentabilidade da Carteira                              │
│                                                            │
│        ▲                                                   │
│      ▲   ▲                                                 │
│    ▲       ▲                                               │
│  ▲           ▲                                             │
│▲               ▲                                           │
│└─────────────────────────────────────────────────────────┘│
│ [1D] [7D] [1M] [3M] [6M] [1Y] [Tudo]   [Comparar IFIX]    │
└─────────────────────────────────────────────────────────────┘
```

### 3. Módulo "Minhas Oportunidades"
```
┌─────────────────────────────────────────────────────────────┐
│ 🎯 Minhas Oportunidades                                    │
├─────────────────────────────────────────────────────────────┤
│ 🟢 HGLG11 - CSHG Logística                                 │
│    Score: 85/100 • Recomendação: COMPRAR                   │
│    Preço: R$ 185,50 • DY: 8,2% • P/VP: 1,05               │
│    [Ver Análise] [Adicionar Alerta]                        │
├─────────────────────────────────────────────────────────────┤
│ 🟡 VISC11 - Vinci Shopping                                 │
│    Score: 72/100 • Recomendação: MANTER                    │
│    Preço: R$ 98,30 • DY: 9,1% • P/VP: 0,95                │
│    [Ver Análise] [Adicionar Alerta]                        │
├─────────────────────────────────────────────────────────────┤
│ 🔴 BRCR11 - FII BC Fund                                    │
│    Score: 35/100 • Recomendação: EVITAR                    │
│    Preço: R$ 65,20 • DY: 4,2% • P/VP: 1,45                │
│    [Ver Análise] [Ver Detalhes]                            │
└─────────────────────────────────────────────────────────────┘
```

### 4. Filtros e Busca
```
┌─────────────────────────────────────────────────────────────┐
│ 🔍 Buscar FII...                                           │
├─────────────────────────────────────────────────────────────┤
│ Tipo: [Todos ▼]  Setor: [Todos ▼]  Ordenar: [Score ▼]      │
│ [Tijolo] [Papel] [Híbrido]                                 │
└─────────────────────────────────────────────────────────────┘
```

## Páginas Individuais

### Página de Análise de FII
```
┌─────────────────────────────────────────────────────────────┐
│ ← Voltar          HGLG11 - CSHG Logística          ⭐       │
├─────────────────────────────────────────────────────────────┤
│ 🟢 COMPRAR • Score: 85/100                                 │
├─────────────────────────────────────────────────────────────┤
│ 💰 Preço Atual: R$ 185,50 (+2,15%)                         │
│ 📊 Dividend Yield: 8,2%                                    │
│ 🏢 P/VP: 1,05                                              │
│ 🏠 Vacância: 2,1%                                          │
│ 📈 Volume: R$ 1.250.000                                    │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ 📈 Gráfico de Preços                                        │
│ [1D] [7D] [1M] [3M] [6M] [1Y]                               │
│                                                            │
│        ▲                                                   │
│      ▲   ▲                                                 │
│    ▲       ▲                                               │
│  ▲           ▲                                             │
│▲               ▲                                           │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ 🎯 Predições de IA                                          │
├─────────────────────────────────────────────────────────────┤
│ 📅 Em 30 dias: R$ 192,30 (faixa: R$ 184-201)               │
│ 📅 Em 90 dias: R$ 198,50 (faixa: R$ 185-212)               │
│ 🎲 Volatilidade: Baixa (0,15)                              │
│ 📊 Sharpe Ratio: 1,8                                       │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ 📋 Justificativa da Recomendação                           │
├─────────────────────────────────────────────────────────────┤
│ ✅ Dividend yield atrativo de 8,2%                         │
│ ✅ P/VP favorável de 1,05                                   │
│ ✅ Baixa vacância física de 2,1%                            │
│ ✅ Alta liquidez diária                                     │
│ ⚠️  Setor logístico pode ser volátil                        │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ 🔔 Configurar Alertas                                       │
├─────────────────────────────────────────────────────────────┤
│ Quando o preço cair abaixo de R$ 180,00                     │
│ [E-mail] [Telegram] [Push]                                  │
│                                                            │
│ Quando o dividend yield subir acima de 9%                   │
│ [E-mail] [Telegram]                                         │
│                                                            │
│ [Salvar Alertas]                                            │
└─────────────────────────────────────────────────────────────┘
```

## Design System

### Cores
```css
/* Tema Principal */
--primary-green: #10B981;    /* Verde para comprar/recomendar */
--primary-yellow: #F59E0B;   /* Amarelo para manter */
--primary-red: #EF4444;      /* Vermelho para evitar */

/* Estados */
--success: #10B981;
--warning: #F59E0B;
--error: #EF4444;
--info: #3B82F6;

/* Neutras */
--gray-50: #F9FAFB;
--gray-100: #F3F4F6;
--gray-200: #E5E7EB;
--gray-300: #D1D5DB;
--gray-400: #9CA3AF;
--gray-500: #6B7280;
--gray-600: #4B5563;
--gray-700: #374151;
--gray-800: #1F2937;
--gray-900: #111827;

/* Background */
--bg-primary: #FFFFFF;
--bg-secondary: #F9FAFB;
--bg-tertiary: #F3F4F6;
```

### Tipografia
```css
/* Font Family */
--font-primary: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;

/* Font Sizes */
--text-xs: 0.75rem;    /* 12px */
--text-sm: 0.875rem;   /* 14px */
--text-base: 0.9375rem; /* 15px */
--text-lg: 1.125rem;   /* 18px */
--text-xl: 1.25rem;    /* 20px */
--text-2xl: 1.5rem;    /* 24px */
--text-3xl: 1.875rem;  /* 30px */
--text-4xl: 2.25rem;   /* 36px */

/* Font Weights */
--font-light: 300;
--font-normal: 400;
--font-medium: 500;
--font-semibold: 600;
--font-bold: 700;
```

### Componentes Base

#### Button
```jsx
const Button = ({ variant, size, children, ...props }) => {
  const baseClasses = "font-medium rounded-lg transition-colors focus:outline-none focus:ring-2";

  const variants = {
    primary: "bg-primary-green text-white hover:bg-green-600 focus:ring-green-500",
    secondary: "bg-gray-200 text-gray-900 hover:bg-gray-300 focus:ring-gray-500",
    danger: "bg-primary-red text-white hover:bg-red-600 focus:ring-red-500",
  };

  const sizes = {
    sm: "px-3 py-1.5 text-sm",
    md: "px-4 py-2 text-base",
    lg: "px-6 py-3 text-lg",
  };

  return (
    <button
      className={`${baseClasses} ${variants[variant]} ${sizes[size]}`}
      {...props}
    >
      {children}
    </button>
  );
};
```

#### Card
```jsx
const Card = ({ title, children, className = "" }) => (
  <div className={`bg-white rounded-lg shadow-sm border border-gray-200 ${className}`}>
    {title && (
      <div className="px-6 py-4 border-b border-gray-200">
        <h3 className="text-lg font-semibold text-gray-900">{title}</h3>
      </div>
    )}
    <div className="p-6">
      {children}
    </div>
  </div>
);
```

#### Status Badge
```jsx
const StatusBadge = ({ status, children }) => {
  const statusStyles = {
    comprar: "bg-green-100 text-green-800 border-green-200",
    manter: "bg-yellow-100 text-yellow-800 border-yellow-200",
    evitar: "bg-red-100 text-red-800 border-red-200",
  };

  return (
    <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium border ${statusStyles[status]}`}>
      {children}
    </span>
  );
};
```

## Responsividade

### Breakpoints
```css
/* Mobile First */
--breakpoint-sm: 640px;   /* Small tablets */
--breakpoint-md: 768px;   /* Tablets */
--breakpoint-lg: 1024px;  /* Laptops */
--breakpoint-xl: 1280px;  /* Desktops */
--breakpoint-2xl: 1536px; /* Large desktops */
```

### Layout Responsivo
```jsx
// Dashboard Grid
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
  {/* Cards */}
</div>

// Navigation
<div className="hidden md:block">
  {/* Desktop sidebar */}
</div>
<div className="md:hidden">
  {/* Mobile menu */}
</div>
```

## Interações e Micro-animações

### Hover Effects
```css
.card-hover {
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.card-hover:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
}
```

### Loading States
```jsx
const LoadingSpinner = () => (
  <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-primary-green"></div>
);

const SkeletonLoader = () => (
  <div className="animate-pulse">
    <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
    <div className="h-4 bg-gray-200 rounded w-1/2"></div>
  </div>
);
```

### Transições de Estado
```jsx
const [isLoading, setIsLoading] = useState(false);

const handleAnalysis = async () => {
  setIsLoading(true);
  try {
    const result = await analyzeFii(codigo);
    // Handle success
  } catch (error) {
    // Handle error
  } finally {
    setIsLoading(false);
  }
};
```

## Acessibilidade

### ARIA Labels
```jsx
<button aria-label="Adicionar HGLG11 aos favoritos">
  <StarIcon />
</button>
```

### Focus Management
```jsx
const Modal = ({ isOpen, onClose, children }) => {
  const modalRef = useRef();

  useEffect(() => {
    if (isOpen) {
      modalRef.current.focus();
    }
  }, [isOpen]);

  return (
    <div role="dialog" aria-modal="true" ref={modalRef} tabIndex={-1}>
      {children}
    </div>
  );
};
```

### Color Contrast
- Todos os textos atendem WCAG AA (contraste mínimo 4.5:1)
- Estados de foco são claramente visíveis
- Modo escuro opcional para usuários sensíveis à luz

## Performance

### Lazy Loading
```jsx
const LazyChart = lazy(() => import('./components/Chart'));

const Dashboard = () => (
  <Suspense fallback={<SkeletonLoader />}>
    <LazyChart />
  </Suspense>
);
```

### Virtual Scrolling para Listas Grandes
```jsx
import { FixedSizeList as List } from 'react-window';

const FiiList = ({ fiis }) => (
  <List
    height={400}
    itemCount={fiis.length}
    itemSize={50}
  >
    {({ index, style }) => (
      <div style={style}>
        <FiiItem fii={fiis[index]} />
      </div>
    )}
  </List>
);
```

Este design system cria uma experiência coesa, acessível e performática para análise de FIIs.
