"use server"

import { db } from "@/db"
import { factoryItems, movements } from "@/db/schema"
import { sql } from "drizzle-orm"
import { unstable_noStore as noStore } from "next/cache"

export async function getDashboardStats() {
    noStore()

    try {
        // 1. Get Today's Sales (Total outflow qty today)
        const today = new Date()
        today.setHours(0, 0, 0, 0)

        const salesToday = await db
            .select({ count: sql<number>`count(*)` })
            .from(movements)
            .where(sql`${movements.movementType} = 'outflow' AND ${movements.movementDate} >= ${today.toISOString()}`)

        // 2. Get Items needing attention (below reorder point)
        const lowStock = await db
            .select({ count: sql<number>`count(*)` })
            .from(factoryItems)
            .where(sql`${factoryItems.currentStock} <= ${factoryItems.leadTimeDays}`) // Using leadTimeDays as a proxy for reorder since we didn't add reorder to factoryItems

        // 3. Get Total Inventory Quantity
        const totalQty = await db
            .select({ sum: sql<number>`sum(${factoryItems.currentStock})` })
            .from(factoryItems)

        // 4. Get Total Product Types
        const productTypes = await db
            .select({ count: sql<number>`count(*)` })
            .from(factoryItems)

        return {
            salesCount: Number(salesToday[0]?.count || 0),
            lowStockCount: Number(lowStock[0]?.count || 0),
            totalInventory: Math.round(Number(totalQty[0]?.sum || 0)),
            productCount: Number(productTypes[0]?.count || 0)
        }
    } catch (error) {
        console.error("Failed to fetch dashboard stats:", error)
        return {
            salesCount: 0,
            lowStockCount: 0,
            totalInventory: 0,
            productCount: 0
        }
    }
}
